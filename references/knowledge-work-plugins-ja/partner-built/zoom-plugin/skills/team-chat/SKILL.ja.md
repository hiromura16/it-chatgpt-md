# チームチャット

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/team-chat/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/team-chat/SKILL.md`

## 定義情報

- 登録名　`build-zoom-team-chat-app`
- 用途　「Zoom Teamチャットのリファレンススキル。ユーザースコープのメッセージング統合、チャットボット体験、豊富なカード、ボタン、スラッシュコマンド、またはWebhookをチャットするときにチャットワークフローにルーティングした後に使用します。」
呼び出しの例
  - 「チームチャットをZoom」
  - 「Zoomチャットボット」
  - 「Zoomメッセージング」
  - 「チームチャットAPI」
  - 「チャットボットAPI」
  - "zoom slashコマンド"
  - 「Zoomチャット統合」


# /build-zoom-team-chat-app

Zoom Teamチャットの統合の背景参照。 ワークフローが明確で、特にTeam Chat APIとChatbot APIの区別事項をチームチャットAPIに渡すと、この使用してください。

## この最初の(気候)を読む

異なる統合タイプは2種類ありますが、変更できません。

1. **チームチャット API(ユーザータイプ)**
   - メッセージを実際の認証されたユーザーとして送信する
   - 用途 **ユーザー OAuth** ( `authorization_code` )
   - エンドポイントファミリー: `/v2/chat/users/...`

2. **チャットボット API (ボットタイプ)**
   - ボット ID としてメッセージを送信する
   - 用途 **クライアント認証** ( `client_credentials` )
   - エンドポイントファミリー: `/v2/im/chat/messages`

初期に間違ったタイプを選択した場合、 auth/scopes/endpoints すべての不一致と実装は失敗します。

**公式ドキュメント**: https://developers.zoom.us/docs/team-chat/  
**チャットボットドキュメント**: https://developers.zoom.us/docs/team-chat/chatbot/extend/  
**API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/chatbot/

## クイックリンク

**チームチャットに新しい? このパスに従ってください:**

1. [スタート](get-started.md) - エンドツーエンド高速パス(ユーザータイプとボットタイプ)
2. [API を選択](concepts/api-selection.md) - チームチャットAPIとチャットボットAPI
3. [環境設定](concepts/environment-setup.md) - 認証、スコープ、アプリの設定
4. [OAuth セットアップ](examples/oauth-setup.md) - 認証フローの完全化
5. [送信メッセージ](examples/send-message.md) - メッセージを送信する作業コード

**参照:**
- [チャットボットメッセージカード](references/message-cards.md) - カードの構成要素の完全な参照
- [Webhookイベント](references/webhook-events.md) - すべての webhook イベントの種類
- [API リファレンス](references/api-reference.md) - エンドポイント、メソッド、パラメータ
- [サンプルアプリケーション](references/samples.md) - 10+公式サンプルアプリ
- **統合インデックス** - このファイルで下のセクションを参照してください。

**問題がありますか?**
- 認証エラー → [OAuth トラブルシューティング](troubleshooting/oauth-issues.md)
- イベントを受けていないWebhook → [Webhookセットアップガイド](troubleshooting/webhook-issues.md)
- 送信しないメッセージ → [よくある問題](troubleshooting/common-issues.md)
- クイックチェックで始める → [5分ランブック](RUNBOOK.md)

**OAuth エンドポイントのサンティチェック:**
- URL の承認: `https://zoom.us/oauth/authorize`
- トークン URL: `https://zoom.us/oauth/token`
- `/oauth/token` が 404/HTML を返す場合は、 `https://zoom.us/oauth/token` を使用します。

**インタラクティブボットの構築**
- [ボタンアクション](examples/button-actions.md) - ハンドルボタンをクリック
- [フォーム提出](examples/form-submissions.md) - プロセスフォームデータ
- [コマンドをスラッシュする](examples/slash-commands.md) - カスタムコマンドを作成する

## クイック意思決定:どのAPI?

| ユースケース | API を使用する |
|----------|------------|
| 通知を送信します。 scripts/CI/CD | **チームチャット API** |
| ユーザとしてメッセージの自動化 | **チームチャット API** |
| インタラクティブチャットボットの構築 | **チャットボット API** |
| slashコマンドへの対応 | **チャットボット API** |
| ボタン/フォームでメッセージを作成する | **チャットボット API** |
| ユーザのインタラクションを処理 | **チャットボット API** |

### チームチャット API (ユーザーレベル)
- 送信されたメッセージは**認証されたユーザー**で表示されます。
- 必要事項**ユーザー OAuth** ( authorization_code フロー)
- エンドポイント: `POST https://api.zoom.us/v2/chat/users/me/messages`
- 範囲: `chat_message:write` , `chat_channel:read`

### Chatbot API (ボットレベル)
- 送信されたメッセージが、 **ボット**
- 必須条件 **クライアント認証** 助成金
- エンドポイント: `POST https://api.zoom.us/v2/im/chat/messages`
- スコープ: `imchat:bot` (自動追加)
- **豊富なカード** : ボタン、フォーム、ドロップダウン、画像

## 前提条件

### システム要件

- Zoomアカウント
- 口座所有者、管理者、または **開発者のためのZoom** 役割が有効
  - 有効にするには: **ユーザー管理** → **役割の** → **ロール設定** → **高度な機能** → 有効 **開発者のためのZoom**

### Zoomアプリを作成する

1. 行き方 [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
2. クリック **開発** → **アプリのビルド**
3. 選択する **一般的なアプリ** (OAuth)

> ⚠️ **Server-to-Server OAuth を使用しないでください** - S2S アプリはチャットボット/チームチャット機能はありません。一般的なアプリ(OAuth)のみがチャットボットをサポートしています。

### 必須資格情報

Zoomマーケットプレイス → アプリ:

| 資格情報 | 所在地:東京都 | によって使用される |
|------------|----------|---------|
| クライアントID | アプリの認証 → 開発 | どちらの API も |
| クライアントシークレット | アプリの認証 → 開発 | どちらの API も |
| 口座ID | アプリの認証 → 開発 | チャットボット API |
| ボット・ジェイド | 機能 → チャットボット → ボット認証 | チャットボット API |
| 秘密トークン | 機能 → チームチャットサブスクリプション | チャットボット API |

**おすすめ** : [環境設定ガイド](concepts/environment-setup.md) 設定を完了します。

## クイックスタート:チームチャットAPI

ユーザとしてメッセージを送信する:

``````text
// 1. OAuth 経由でアクセストークンを取得
const accessToken = await getOAuthToken(); // 例/oauth-setup.md を参照してください。

// 2. チャンネルにメッセージを送信する
const response = await fetch('https://api.zoom.us/v2/chat/users/me/messages', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${accessToken}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    message: 'Hello from CI/CD pipeline!',
    to_channel: 'CHANNEL_ID'
  })
});

const data = await response.json();
// . . . msg_abc123 ", " date_time ": "2024-01-15T10:30:00Z" }
``````

**完全な例**: [送信メッセージガイド](examples/send-message.md)

## クイックスタート:チャットボットAPI

インタラクティブチャットボットを作成する:

``````text
// 1. チャットボットトークンの取得 ( client_credentials )
async function getChatbotToken() {
  const credentials = Buffer.from(
    `${CLIENT_ID}:${CLIENT_SECRET}`
  ).toString('base64');
  
  const response = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      'Authorization': `Basic ${credentials}`,
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: 'grant_type=client_credentials'
  });
  
  return (await response.json()).access_token;
}

// 2. チャットボットメッセージをボタンで送信する
const response = await fetch('https://api.zoom.us/v2/im/chat/messages', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${accessToken}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    robot_jid: process.env.ZOOM_BOT_JID,
    to_jid: payload.toJid,           // webhookから
    account_id: payload.accountId,   // webhookから
    content: {
      head: {
        text: 'Build Notification',
        sub_head: { text: 'CI/CD Pipeline' }
      },
      body: [
        { type: 'message', text: 'Deployment successful!' },
        {
          type: 'fields',
          items: [
            { key: 'Branch', value: 'main' },
            { key: 'Commit', value: 'abc123' }
          ]
        },
        {
          type: 'actions',
          items: [
            { text: 'View Logs', value: 'view_logs', style: 'Primary' },
            { text: 'Dismiss', value: 'dismiss', style: 'Default' }
          ]
        }
      ]
    }
  })
});
``````

**完全な例**: [チャットボットセットアップガイド](examples/chatbot-setup.md)

## 主な機能

### チームチャット API

| 機能 | 説明 |
|---------|-------------|
| **メッセージを送信する** | メッセージをチャンネルやダイレクトメッセージに投稿 |
| **リストチャネル** | ユーザのチャンネルをメタデータで取得 |
| **チャネルを作成する** | 公開/プライベートチャネルをプログラム的に作成 |
| **スレッド返信** | スレッド内の特定のメッセージに返信 |
| **Edit/Delete** | メッセージの変更または削除 |

### チャットボット API

| 機能 | 説明 |
|---------|-------------|
| **豊富なメッセージカード** | Headers, images, fields, buttons, forms |
| **コマンドをスラッシュする** | カスタム `/commands` トリガー webhooks |
| **ボタンアクション** | webhookコールバックによるインタラクティブなボタン |
| **フォーム提出** | フォームでユーザー入力を収集 |
| **ドロップダウンセレクト** | チャネル、メンバー、日付/時刻ピッカー |
| **LLM の統合** | クラウデ、GPTなどとの簡単な統合 |

## Webhookイベント(チャットボットAPI)

| イベント情報 | トリガー | ユースケース |
|-------|---------|----------|
| `bot_notification` | ユーザーメッセージボットまたはスラッシュコマンドを使用する | プロセスコマンド、LLM の統合 |
| `bot_installed` | ボットがアカウントに追加 | ボット状態を初期化 |
| `interactive_message_actions` | ボタンをクリック | ボタン操作の処理 |
| `chat_message.submit` | フォーム送信 | プロセスフォームデータ |
| `app_deauthorized` | ボット削除 | クリーンアップ |

**おすすめ**: [Webhook イベント 参照](references/webhook-events.md)

## メッセージカード部品

これらのコンポーネントを使用して豊富なインタラクティブメッセージを生成します。

| コンポーネント | 説明 |
|-----------|-------------|
| **ヘッダー** | タイトルとサブタイトル |
| **インフォメーション** | テキストをクリア |
| **フィールド** | キー値のペア |
| **アクション** | ボタン(プライマリ、危険、デフォルトスタイル) |
| **セクション** | 着色されたサイドバーのグループ化 |
| **添付ファイル** | リンク付きの画像 |
| **分岐器** | 横線 |
| **form_field** | テキスト入力 |
| **ドロップダウン** | メニュー |
| **date_picker** | 日 時 分 選 定 料 |

**おすすめ** : [メッセージカード参照](references/message-cards.md) 完全なコンポーネントのカタログ

## 建築パターン

### チャットボットのライフサイクル

``````text
ユーザータイプ /command → Webhook が受信 bot_notification
                            ↓
                     payload.cmd = "ユーザの入力"
                            ↓
                     プロセスコマンド
                            ↓
                     sendChatbotMessage() で応答を送信
``````

### LLM の統合パターン

``````text
case 'bot_notification': {
  const { toJid, cmd, accountId } = payload;
  
  // 1. LLM を呼び出します
  const llmResponse = await callClaude(cmd);
  
  // 2. 応答を戻す
  await sendChatbotMessage(toJid, accountId, {
    body: [{ type: 'message', text: llmResponse }]
  });
}
``````

**おすすめ**: [LLMインテグレーションガイド](examples/llm-integration.md)

## サンプルアプリケーション

| 仕様 | 説明 | リンク集 |
|--------|-------------|------|
| **チャットボットクイックスタート** | 公式チュートリアル(推奨開始) | [GitHub](https://github.com/zoom/chatbot-nodejs-quickstart) |
| **クラウデチャットボット** | 人類学のクラウデとAIチャットボット | [GitHub](https://github.com/zoom/zoom-chatbot-claude-sample) |
| **チャットボットを不満** | データベースでの画像検索 | [GitHub](https://github.com/zoom/unsplash-chatbot) |
| **ERPチャットボット** | Oracle ERP(スケジュールされたアラート) | [GitHub](https://github.com/zoom/zoom-erp-chatbot-sample) |
| **タスクマネージャ** | 完全なCRUDアプリ | [GitHub](https://github.com/zoom/task-manager-sample) |

**おすすめ** : [サンプルアプリケーションガイド](references/samples.md) 全10サンプルの解析

## 共通の操作

### チャネルへのメッセージ送信

``````text
// チームチャット API
await fetch('https://api.zoom.us/v2/chat/users/me/messages', {
  method: 'POST',
  headers: { 'Authorization': `Bearer ${token}` },
  body: JSON.stringify({
    message: 'Hello!',
    to_channel: 'CHANNEL_ID'
  })
});
``````

### ハンドルボタン クリック

``````text
// Webhookハンドラ
case 'interactive_message_actions': {
  const { actionItem, toJid, accountId } = payload;
  
  if (actionItem.value === 'approve') {
    await sendChatbotMessage(toJid, accountId, {
      body: [{ type: 'message', text: '✅ Approved!' }]
    });
  }
}
``````

### Webhook の署名を検証する

``````text
function verifyWebhook(req) {
  const message = `v0:${req.headers['x-zm-request-timestamp']}:${JSON.stringify(req.body)}`;
  const hash = crypto.createHmac('sha256', process.env.ZOOM_VERIFICATION_TOKEN)
    .update(message)
    .digest('hex');
  return req.headers['x-zm-signature'] === `v0=${hash}`;
}
``````

## 導入事例

### ローカル開発のためのngrok

``````text
# ngrokをインストール
npm install -g ngrok

# ローカルサーバを露光
ngrok http 4000

# ZoomマーケットプレイスでHTTPS URLをボットエンドポイントURLとして使用
# 事例: https://abc123.ngrok.io/webhook
``````

### 生産の展開

**おすすめ** : [導入ガイド](concepts/deployment.md) の:
- Nginxリバースプロキシ設定
- ベースパス構成
- OAuth リダイレクト URI 設定

## 制限事項

| 制限なし | バリュー |
|-------|-------|
| メッセージの長さ | 4,096 文字 |
| ファイル サイズ | 512メガバイト |
| チャンネルごとのメンバー | 10,000 |
| ユーザごとのチャネル | 500 |

## セキュリティベストプラクティス

1. **Webhook 署名を検証する** - 常に検証します `x-zm-signature` ヘッダー
2. **メッセージのサニタイズ** - 4096文字に制限し、制御文字を削除します
3. **JID の検証** - チェック形式: `user@domain` または `channel@domain`
4. **環境変数** - 決してハードコードの認証
5. **HTTPS の使用** - 生産のwebhooksのために要求される

**おすすめ**: [セキュリティベストプラクティス](concepts/security.md)

## 完全なドキュメントライブラリ

### コアコンセプト(スタート!)
- [API 選択ガイド](concepts/api-selection.md) - チームチャットAPIとチャットボットAPIを選択する
- [環境設定](concepts/environment-setup.md) - 完全な認証ガイド
- [認証フロー](concepts/authentication.md) - OAuth とクライアントの認証
- [Webhook アーキテクチャ](concepts/webhooks.md) - Webhooks の仕組み
- [メッセージカード構成](concepts/message-structure.md) - カードコンポーネント階層

### 完全な例
- [OAuth セットアップ](examples/oauth-setup.md) - フルOAuth実装
- [送信メッセージ](examples/send-message.md) - チームチャットAPIメッセージ送信
- [チャットボットセットアップ](examples/chatbot-setup.md) - Webhooks でチャットボットを完全完了
- [ボタンアクション](examples/button-actions.md) - インタラクティブなボタンを扱います
- [フォーム提出](examples/form-submissions.md) - プロセスフォームデータ
- [コマンドをスラッシュする](examples/slash-commands.md) - カスタムコマンドを作成する
- [LLM の統合](examples/llm-integration.md) - クラウデ/GPT統合
- [スケジュールされたアラート](examples/scheduled-alerts.md) - トロン + 着信webhooks
- [チャネル管理](examples/channel-management.md) - チャンネルの作成/管理

### 参考資料
- [API リファレンス](references/api-reference.md) - すべてのエンドポイントとメソッド
- [Webhookイベント](references/webhook-events.md) - 完全なイベント参照
- [メッセージカード](references/message-cards.md) - カードコンポーネント
- [サンプルアプリケーション](references/samples.md) - 10個の公式サンプルの解析
- [エラーコード](references/error-codes.md) - エラー処理ガイド

### 問題への対処
- [OAuth の問題](troubleshooting/oauth-issues.md) - 認証障害
- [Webhook の問題](troubleshooting/webhook-issues.md) - Webhookデバッグ
- [よくある問題](troubleshooting/common-issues.md) - クイック診断

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/team-chat/
- **API リファレンス**: https://developers.zoom.us/docs/api/rest/reference/chatbot/
- **フォーラム**: https://devforum.zoom.us/
- **App マーケットプレイス**: https://marketplace.zoom.us/

---

**助けを必要として下さいか。** 統合インデックスセクションで、完全なナビゲーションが始まります。

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

Zoomチームチャットのスキルを習得するための完全なナビゲーションガイド。

## クイックスタートパス

- ここから始めます: [スタート](get-started.md)
- まずはトラブルシューティングを高速化: [5分ランブック](RUNBOOK.md)

### Path 1: チームチャット API (ユーザーレベルのメッセージング)

ユーザアカウントとしてメッセージを送信するため。

1. [API 選択ガイド](concepts/api-selection.md) - チームチャットAPIが正しいか確認
2. [環境設定](concepts/environment-setup.md) - 資格情報の取得
3. [OAuth セットアップ例](examples/oauth-setup.md) - 認証の実装
4. [送信メッセージ例](examples/send-message.md) - 初めてのメッセージを送信する

### Path 2:チャットボットAPI(インタラクティブボット)

豊富なメッセージでインタラクティブなチャットボットを構築します。

1. [API 選択ガイド](concepts/api-selection.md) - Chatbot API が正しいか確認
2. [環境設定](concepts/environment-setup.md) - 資格情報の取得(ボットJIDを含む)
3. [Webhook アーキテクチャ](concepts/webhooks.md) - Webhookイベントの理解
4. [チャットボット設定例](examples/chatbot-setup.md) - 最初のボットをビルドする
5. [メッセージカード参照](references/message-cards.md) - リッチメッセージを作成する

## コアコンセプト

両 API の必須理解

| ドキュメント | 説明 |
|----------|-------------|
| [API 選択ガイド](concepts/api-selection.md) | チームチャット API とチャットボット API を選択します。 |
| [環境設定](concepts/environment-setup.md) | 完全な認証情報とアプリの設定 |
| [認証フロー](concepts/authentication.md) | OAuth とクライアントの認証 |
| [Webhook アーキテクチャ](concepts/webhooks.md) | Webhooks の仕組み(Chatbot API) |
| [メッセージカード構成](concepts/message-structure.md) | カードコンポーネント階層 |
| [導入ガイド](concepts/deployment.md) | 製造展開戦略 |
| [セキュリティベストプラクティス](concepts/security.md) | 統合をセキュアに |

## 完全な例

一般的なシナリオの作業コード。

### 認証
| 例 | 説明 |
|---------|-------------|
| [OAuth セットアップ](examples/oauth-setup.md) | ユーザー OAuth フローの実装 |
| [トークン管理](examples/token-management.md) | トークンをリフレッシュし、処理を満たす |

### 基本操作
| 例 | 説明 |
|---------|-------------|
| [送信メッセージ](examples/send-message.md) | チームチャット API メッセージ送信 |
| [チャットボットセットアップ](examples/chatbot-setup.md) | Webhooks でチャットボットを完了 |
| [リストチャネル](examples/channel-management.md) | ユーザーのチャンネルを取得する |
| [チャネルを作成する](examples/channel-management.md) | パブリック/プライベートチャネルを作成する |

### インタラクティブ機能(チャットボットAPI)
| 例 | 説明 |
|---------|-------------|
| [ボタンアクション](examples/button-actions.md) | ハンドルボタンをクリック |
| [フォーム提出](examples/form-submissions.md) | プロセスフォームデータ |
| [コマンドをスラッシュする](examples/slash-commands.md) | カスタムコマンドを作成する |
| [ドロップダウンセレクト](examples/dropdown-selects.md) | チャネル/メンバーピッカー |

### 高度な統合
| 例 | 説明 |
|---------|-------------|
| [LLM の統合](examples/llm-integration.md) | 統合 Claude/GPT |
| [スケジュールされたアラート](examples/scheduled-alerts.md) | トロン + 着信webhooks |
| [データベースの統合](examples/database-integration.md) | 会話状態を保存 |
| [マルチステップワークフロー](examples/multi-step-workflows.md) | 複雑なユーザーインタラクション |

## 参考資料

### API ドキュメント
| 参考資料 | 説明 |
|-----------|-------------|
| [API リファレンス](references/api-reference.md) | ポインターと共通エンドポイント |
| [Webhookイベント](references/webhook-events.md) | イベントの種類とチェックリストの取り扱い |
| [メッセージカード](references/message-cards.md) | カードコンポーネント |
| [エラーコード](references/error-codes.md) | エラー処理ガイド |

### サンプルアプリケーション
| 参考資料 | 説明 |
|-----------|-------------|
| [サンプルアプリケーション](references/samples.md) | アプリのインデックス/ノートのサンプル |

### フィールドガイド
| 参考資料 | 説明 |
|-----------|-------------|
| [JID フォーマット](references/jid-formats.md) | JID 識別子の理解 |
| [スコープ参照](references/scopes.md) | 共通スコープ |
| [レート制限](references/rate-limits.md) | 脅威の指導 |

## 問題への対処

| ガイド | 説明 |
|-------|-------------|
| [よくある問題](troubleshooting/common-issues.md) | 迅速な診断とソリューション |
| [OAuth の問題](troubleshooting/oauth-issues.md) | 認証障害 |
| [Webhook の問題](troubleshooting/webhook-issues.md) | Webhook デバッグ |
| [メッセージの問題](troubleshooting/message-issues.md) | 問題の送信メッセージ |
| [展開課題](troubleshooting/deployment-issues.md) | 生産問題 |

## 建築パターン

### チャットボットのライフサイクル

``````text
ユーザーアクション → Webhook → プロセス → 応答
``````

### LLM の統合パターン

``````text
ユーザ入力 → チャットボットが受け取る → コールLM → 応答を送信
``````

### 承認ワークフローパターン

``````text
リクエスト → ボタンでカードを送信 → ユーザクリック → ステータスの更新 → 通知
``````

## 一般的な使用事例

### 通知の通知
- CI/CD ビルド通知
- サーバー監視アラート
- スケジュールレポート
- システムヘルスチェック

### ワークフロー
- 承認の要求
- タスクの割り当て
- ステータス更新
- フォーム投稿

### 統合
- LLM 支援者
- データベースのクエリ
- 外部API統合
- ファイル/画像共有

### オートメーション
- スケジュールされたメッセージ
- 自動応答
- データ収集
- レポート生成

## リソースリンク

### 公式ドキュメント
- [チームチャットドキュメント](https://developers.zoom.us/docs/team-chat/) - オフィシャル・ビューロー
- [チャットボット・ドキュメント](https://developers.zoom.us/docs/team-chat/chatbot/extend/) - チャットボットガイド
- [API リファレンス](https://developers.zoom.us/docs/api/rest/reference/chatbot/) - REST API ドキュメント
- [App マーケットプレイス](https://marketplace.zoom.us/) - アプリの作成と管理

### サンプルコード
- [チャットボットクイックスタート](https://github.com/zoom/chatbot-nodejs-quickstart) - 公式チュートリアル
- [クラウデチャットボット](https://github.com/zoom/zoom-chatbot-claude-sample) - AI統合
- [チャットボットを不満](https://github.com/zoom/unsplash-chatbot) - 画像検索ボット
- [ERPチャットボット](https://github.com/zoom/zoom-erp-chatbot-sample) - 企業統合
- [タスクマネージャ](https://github.com/zoom/task-manager-sample) - フルクラウドアプリ

### ツール
- [アプリカードビルダー](https://appssdk.zoom.us/cardbuilder/) - ビジュアルカードデザイナー
- [ナグロク](https://ngrok.com/) - ローカルWebhookテスト
- [ポストマン](https://www.postman.com/) - API のテスト

### コミュニティ
- [開発者フォーラム](https://devforum.zoom.us/) - 質問
- [GitHub ディスカッション](https://github.com/zoom) - コミュニティサポート
- [開発者サポート](https://devsupport.zoom.us) - オフィシャルサポート

## ドキュメントのステータス

### ✅ 完了
- 主力.mdの記入項目ポイント
- API 選択ガイド
- 環境設定
- Webhook アーキテクチャ
- チャットボット設定例(完全作業コード)
- メッセージカード参照
- 一般的な問題のトラブルシューティング

### リリースの終了(高い優先度)
- OAuth セットアップ例
- 送信メッセージ例
- ボタンアクション例
- LLM の統合の例
- Webhook イベント 参照
- API リファレンス
- サンプルアプリケーション分析

### プランド(優先度が低い)
- フォーム提出例
- チャネル管理例
- データベースの統合例
- エラーコード参照
- レート制限ガイド
- 導入のトラブルシューティング

## スタートチェックリスト

### チームチャットAPI

- [ ] 読む [API 選択ガイド](concepts/api-selection.md)
- [ ] 完了 [環境設定](concepts/environment-setup.md)
- [ ] クライアントID、クライアントシークレットを取得
- [ ] 必要なスコープを追加します。
- [ ] OAuth フローの実装
- [ ] まずはメッセージを送る

### Chatbot API の使い方

- [ ] 読む [API 選択ガイド](concepts/api-selection.md)
- [ ] 完了 [環境設定](concepts/environment-setup.md)
- [ ] クライアント ID、クライアントシークレット、ボット JID、シークレットトークン、アカウント ID の取得
- [ ] チームチャット機能を有効にする
- [ ] ボットエンドポイント URL と Slash コマンドの設定
- [ ] ローカルテスト用のngrokを設定する
- [ ] webhookハンドラの実装
- [ ] チャットボットメッセージを送信する

## バージョン履歴

- **v1.0** (2026-02-09) - 初期の包括的なドキュメント
  - コアコンセプト(API選択、環境設定、webhooks)
  - チャットボットの設定例
  - メッセージカード参照
  - 一般的な問題のトラブルシューティング

## サポート

チームチャットAPIの選定、設定、例、トラブルシューティングのナビゲーションハブとしてこのSKILL.mdを使用します。

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-team-chat-app
description: "Reference skill for Zoom Team Chat. Use after routing to a chat workflow when building user-scoped messaging integrations, chatbot experiences, rich cards, buttons, slash commands, or chat webhooks."
triggers:
  - "zoom team chat"
  - "zoom chatbot"
  - "zoom messaging"
  - "team chat api"
  - "chatbot api"
  - "zoom slash commands"
  - "zoom chat integration"
---

# /build-zoom-team-chat-app

Background reference for Zoom Team Chat integrations. Use this after the workflow is clear, especially when the Team Chat API versus Chatbot API distinction matters.

## Read This First (Critical)

There are two different integration types and they are not interchangeable:

1. **Team Chat API (user type)**
   - Sends messages as a real authenticated user
   - Uses **User OAuth** (`authorization_code`)
   - Endpoint family: `/v2/chat/users/...`

2. **Chatbot API (bot type)**
   - Sends messages as your bot identity
   - Uses **Client Credentials** (`client_credentials`)
   - Endpoint family: `/v2/im/chat/messages`

If you choose the wrong type early, auth/scopes/endpoints all mismatch and implementation fails.

**Official Documentation**: https://developers.zoom.us/docs/team-chat/  
**Chatbot Documentation**: https://developers.zoom.us/docs/team-chat/chatbot/extend/  
**API Reference**: https://developers.zoom.us/docs/api/rest/reference/chatbot/

## Quick Links

**New to Team Chat? Follow this path:**

1. **[Get Started](get-started.md)** - End-to-end fast path (user type vs bot type)
2. **[Choose Your API](concepts/api-selection.md)** - Team Chat API vs Chatbot API
3. **[Environment Setup](concepts/environment-setup.md)** - Credentials, scopes, app configuration
4. **[OAuth Setup](examples/oauth-setup.md)** - Complete authentication flow
5. **[Send First Message](examples/send-message.md)** - Working code to send messages

**Reference:**
- **[Chatbot Message Cards](references/message-cards.md)** - Complete card component reference
- **[Webhook Events](references/webhook-events.md)** - All webhook event types
- **[API Reference](references/api-reference.md)** - Endpoints, methods, parameters
- **[Sample Applications](references/samples.md)** - 10+ official sample apps
- **Integrated Index** - see the section below in this file

**Having issues?**
- Authentication errors → [OAuth Troubleshooting](troubleshooting/oauth-issues.md)
- Webhook not receiving events → [Webhook Setup Guide](troubleshooting/webhook-issues.md)
- Messages not sending → [Common Issues](troubleshooting/common-issues.md)
- Start with quick checks → [5-Minute Runbook](RUNBOOK.md)

**OAuth endpoint sanity check:**
- Authorize URL: `https://zoom.us/oauth/authorize`
- Token URL: `https://zoom.us/oauth/token`
- If `/oauth/token` returns 404/HTML, use `https://zoom.us/oauth/token`.

**Building Interactive Bots?**
- [Button Actions](examples/button-actions.md) - Handle button clicks
- [Form Submissions](examples/form-submissions.md) - Process form data
- [Slash Commands](examples/slash-commands.md) - Create custom commands

## Quick Decision: Which API?

| Use Case | API to Use |
|----------|------------|
| Send notifications from scripts/CI/CD | **Team Chat API** |
| Automate messages as a user | **Team Chat API** |
| Build an interactive chatbot | **Chatbot API** |
| Respond to slash commands | **Chatbot API** |
| Create messages with buttons/forms | **Chatbot API** |
| Handle user interactions | **Chatbot API** |

### Team Chat API (User-Level)
- Messages appear as sent by **authenticated user**
- Requires **User OAuth** (authorization_code flow)
- Endpoint: `POST https://api.zoom.us/v2/chat/users/me/messages`
- Scopes: `chat_message:write`, `chat_channel:read`

### Chatbot API (Bot-Level)
- Messages appear as sent by your **bot**
- Requires **Client Credentials** grant
- Endpoint: `POST https://api.zoom.us/v2/im/chat/messages`
- Scopes: `imchat:bot` (auto-added)
- **Rich cards**: buttons, forms, dropdowns, images

## Prerequisites

### System Requirements

- Zoom account
- Account owner, admin, or **Zoom for developers** role enabled
  - To enable: **User Management** → **Roles** → **Role Settings** → **Advanced features** → Enable **Zoom for developers**

### Create Zoom App

1. Go to [Zoom App Marketplace](https://marketplace.zoom.us/)
2. Click **Develop** → **Build App**
3. Select **General App** (OAuth)

> ⚠️ **Do NOT use Server-to-Server OAuth** - S2S apps don't have the Chatbot/Team Chat feature. Only General App (OAuth) supports chatbots.

### Required Credentials

From Zoom Marketplace → Your App:

| Credential | Location | Used By |
|------------|----------|---------|
| Client ID | App Credentials → Development | Both APIs |
| Client Secret | App Credentials → Development | Both APIs |
| Account ID | App Credentials → Development | Chatbot API |
| Bot JID | Features → Chatbot → Bot Credentials | Chatbot API |
| Secret Token | Features → Team Chat Subscriptions | Chatbot API |

**See**: [Environment Setup Guide](concepts/environment-setup.md) for complete configuration steps.

## Quick Start: Team Chat API

Send a message as a user:

```javascript
// 1. Get access token via OAuth
const accessToken = await getOAuthToken(); // See examples/oauth-setup.md

// 2. Send message to channel
const response = await fetch('https://api.zoom.us/v2/chat/users/me/messages', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${accessToken}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    message: 'Hello from CI/CD pipeline!',
    to_channel: 'CHANNEL_ID'
  })
});

const data = await response.json();
// { "id": "msg_abc123", "date_time": "2024-01-15T10:30:00Z" }
```

**Complete example**: [Send Message Guide](examples/send-message.md)

## Quick Start: Chatbot API

Build an interactive chatbot:

```javascript
// 1. Get chatbot token (client_credentials)
async function getChatbotToken() {
  const credentials = Buffer.from(
    `${CLIENT_ID}:${CLIENT_SECRET}`
  ).toString('base64');
  
  const response = await fetch('https://zoom.us/oauth/token', {
    method: 'POST',
    headers: {
      'Authorization': `Basic ${credentials}`,
      'Content-Type': 'application/x-www-form-urlencoded'
    },
    body: 'grant_type=client_credentials'
  });
  
  return (await response.json()).access_token;
}

// 2. Send chatbot message with buttons
const response = await fetch('https://api.zoom.us/v2/im/chat/messages', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${accessToken}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    robot_jid: process.env.ZOOM_BOT_JID,
    to_jid: payload.toJid,           // From webhook
    account_id: payload.accountId,   // From webhook
    content: {
      head: {
        text: 'Build Notification',
        sub_head: { text: 'CI/CD Pipeline' }
      },
      body: [
        { type: 'message', text: 'Deployment successful!' },
        {
          type: 'fields',
          items: [
            { key: 'Branch', value: 'main' },
            { key: 'Commit', value: 'abc123' }
          ]
        },
        {
          type: 'actions',
          items: [
            { text: 'View Logs', value: 'view_logs', style: 'Primary' },
            { text: 'Dismiss', value: 'dismiss', style: 'Default' }
          ]
        }
      ]
    }
  })
});
```

**Complete example**: [Chatbot Setup Guide](examples/chatbot-setup.md)

## Key Features

### Team Chat API

| Feature | Description |
|---------|-------------|
| **Send Messages** | Post messages to channels or direct messages |
| **List Channels** | Get user's channels with metadata |
| **Create Channels** | Create public/private channels programmatically |
| **Threaded Replies** | Reply to specific messages in threads |
| **Edit/Delete** | Modify or remove messages |

### Chatbot API

| Feature | Description |
|---------|-------------|
| **Rich Message Cards** | Headers, images, fields, buttons, forms |
| **Slash Commands** | Custom `/commands` trigger webhooks |
| **Button Actions** | Interactive buttons with webhook callbacks |
| **Form Submissions** | Collect user input with forms |
| **Dropdown Selects** | Channel, member, date/time pickers |
| **LLM Integration** | Easy integration with Claude, GPT, etc. |

## Webhook Events (Chatbot API)

| Event | Trigger | Use Case |
|-------|---------|----------|
| `bot_notification` | User messages bot or uses slash command | Process commands, integrate LLM |
| `bot_installed` | Bot added to account | Initialize bot state |
| `interactive_message_actions` | Button clicked | Handle button actions |
| `chat_message.submit` | Form submitted | Process form data |
| `app_deauthorized` | Bot removed | Cleanup |

**See**: [Webhook Events Reference](references/webhook-events.md)

## Message Card Components

Build rich interactive messages with these components:

| Component | Description |
|-----------|-------------|
| **header** | Title and subtitle |
| **message** | Plain text |
| **fields** | Key-value pairs |
| **actions** | Buttons (Primary, Danger, Default styles) |
| **section** | Colored sidebar grouping |
| **attachments** | Images with links |
| **divider** | Horizontal line |
| **form_field** | Text input |
| **dropdown** | Select menu |
| **date_picker** | Date selection |

**See**: [Message Cards Reference](references/message-cards.md) for complete component catalog

## Architecture Patterns

### Chatbot Lifecycle

```
User types /command → Webhook receives bot_notification
                            ↓
                     payload.cmd = "user's input"
                            ↓
                     Process command
                            ↓
                     Send response via sendChatbotMessage()
```

### LLM Integration Pattern

```javascript
case 'bot_notification': {
  const { toJid, cmd, accountId } = payload;
  
  // 1. Call your LLM
  const llmResponse = await callClaude(cmd);
  
  // 2. Send response back
  await sendChatbotMessage(toJid, accountId, {
    body: [{ type: 'message', text: llmResponse }]
  });
}
```

**See**: [LLM Integration Guide](examples/llm-integration.md)

## Sample Applications

| Sample | Description | Link |
|--------|-------------|------|
| **Chatbot Quickstart** | Official tutorial (recommended start) | [GitHub](https://github.com/zoom/chatbot-nodejs-quickstart) |
| **Claude Chatbot** | AI chatbot with Anthropic Claude | [GitHub](https://github.com/zoom/zoom-chatbot-claude-sample) |
| **Unsplash Chatbot** | Image search with database | [GitHub](https://github.com/zoom/unsplash-chatbot) |
| **ERP Chatbot** | Oracle ERP with scheduled alerts | [GitHub](https://github.com/zoom/zoom-erp-chatbot-sample) |
| **Task Manager** | Full CRUD app | [GitHub](https://github.com/zoom/task-manager-sample) |

**See**: [Sample Applications Guide](references/samples.md) for analysis of all 10 samples

## Common Operations

### Send Message to Channel

```javascript
// Team Chat API
await fetch('https://api.zoom.us/v2/chat/users/me/messages', {
  method: 'POST',
  headers: { 'Authorization': `Bearer ${token}` },
  body: JSON.stringify({
    message: 'Hello!',
    to_channel: 'CHANNEL_ID'
  })
});
```

### Handle Button Click

```javascript
// Webhook handler
case 'interactive_message_actions': {
  const { actionItem, toJid, accountId } = payload;
  
  if (actionItem.value === 'approve') {
    await sendChatbotMessage(toJid, accountId, {
      body: [{ type: 'message', text: '✅ Approved!' }]
    });
  }
}
```

### Verify Webhook Signature

```javascript
function verifyWebhook(req) {
  const message = `v0:${req.headers['x-zm-request-timestamp']}:${JSON.stringify(req.body)}`;
  const hash = crypto.createHmac('sha256', process.env.ZOOM_VERIFICATION_TOKEN)
    .update(message)
    .digest('hex');
  return req.headers['x-zm-signature'] === `v0=${hash}`;
}
```

## Deployment

### ngrok for Local Development

```bash
# Install ngrok
npm install -g ngrok

# Expose local server
ngrok http 4000

# Use HTTPS URL as Bot Endpoint URL in Zoom Marketplace
# Example: https://abc123.ngrok.io/webhook
```

### Production Deployment

**See**: [Deployment Guide](concepts/deployment.md) for:
- Nginx reverse proxy setup
- Base path configuration
- OAuth redirect URI setup

## Limitations

| Limit | Value |
|-------|-------|
| Message length | 4,096 characters |
| File size | 512 MB |
| Members per channel | 10,000 |
| Channels per user | 500 |

## Security Best Practices

1. **Verify webhook signatures** - Always validate using `x-zm-signature` header
2. **Sanitize messages** - Limit to 4096 chars, remove control characters
3. **Validate JIDs** - Check format: `user@domain` or `channel@domain`
4. **Environment variables** - Never hardcode credentials
5. **Use HTTPS** - Required for production webhooks

**See**: [Security Best Practices](concepts/security.md)

## Complete Documentation Library

### Core Concepts (Start Here!)
- **[API Selection Guide](concepts/api-selection.md)** - Choose Team Chat API vs Chatbot API
- **[Environment Setup](concepts/environment-setup.md)** - Complete credentials guide
- **[Authentication Flows](concepts/authentication.md)** - OAuth vs Client Credentials
- **[Webhook Architecture](concepts/webhooks.md)** - How webhooks work
- **[Message Card Structure](concepts/message-structure.md)** - Card component hierarchy

### Complete Examples
- **[OAuth Setup](examples/oauth-setup.md)** - Full OAuth implementation
- **[Send Message](examples/send-message.md)** - Team Chat API message sending
- **[Chatbot Setup](examples/chatbot-setup.md)** - Complete chatbot with webhooks
- **[Button Actions](examples/button-actions.md)** - Handle interactive buttons
- **[Form Submissions](examples/form-submissions.md)** - Process form data
- **[Slash Commands](examples/slash-commands.md)** - Create custom commands
- **[LLM Integration](examples/llm-integration.md)** - Claude/GPT integration
- **[Scheduled Alerts](examples/scheduled-alerts.md)** - Cron + incoming webhooks
- **[Channel Management](examples/channel-management.md)** - Create/manage channels

### References
- **[API Reference](references/api-reference.md)** - All endpoints and methods
- **[Webhook Events](references/webhook-events.md)** - Complete event reference
- **[Message Cards](references/message-cards.md)** - All card components
- **[Sample Applications](references/samples.md)** - Analysis of 10 official samples
- **[Error Codes](references/error-codes.md)** - Error handling guide

### Troubleshooting
- **[OAuth Issues](troubleshooting/oauth-issues.md)** - Authentication failures
- **[Webhook Issues](troubleshooting/webhook-issues.md)** - Webhook debugging
- **[Common Issues](troubleshooting/common-issues.md)** - Quick diagnostics

## Resources

- **Official Docs**: https://developers.zoom.us/docs/team-chat/
- **API Reference**: https://developers.zoom.us/docs/api/rest/reference/chatbot/
- **Dev Forum**: https://devforum.zoom.us/
- **App Marketplace**: https://marketplace.zoom.us/

---

**Need help?** Start with Integrated Index section below for complete navigation.

---

## Integrated Index

_This section was migrated from `SKILL.md`._

Complete navigation guide for the Zoom Team Chat skill.

## Quick Start Paths

- Start here: [Get Started](get-started.md)
- Fast troubleshooting first: [5-Minute Runbook](RUNBOOK.md)

### Path 1: Team Chat API (User-Level Messaging)

For sending messages as a user account.

1. [API Selection Guide](concepts/api-selection.md) - Confirm Team Chat API is right
2. [Environment Setup](concepts/environment-setup.md) - Get credentials
3. [OAuth Setup Example](examples/oauth-setup.md) - Implement authentication
4. [Send Message Example](examples/send-message.md) - Send your first message

### Path 2: Chatbot API (Interactive Bots)

For building interactive chatbots with rich messages.

1. [API Selection Guide](concepts/api-selection.md) - Confirm Chatbot API is right
2. [Environment Setup](concepts/environment-setup.md) - Get credentials (including Bot JID)
3. [Webhook Architecture](concepts/webhooks.md) - Understand webhook events
4. [Chatbot Setup Example](examples/chatbot-setup.md) - Build your first bot
5. [Message Cards Reference](references/message-cards.md) - Create rich messages

## Core Concepts

Essential understanding for both APIs.

| Document | Description |
|----------|-------------|
| [API Selection Guide](concepts/api-selection.md) | Choose Team Chat API vs Chatbot API |
| [Environment Setup](concepts/environment-setup.md) | Complete credentials and app configuration |
| [Authentication Flows](concepts/authentication.md) | OAuth vs Client Credentials |
| [Webhook Architecture](concepts/webhooks.md) | How webhooks work (Chatbot API) |
| [Message Card Structure](concepts/message-structure.md) | Card component hierarchy |
| [Deployment Guide](concepts/deployment.md) | Production deployment strategies |
| [Security Best Practices](concepts/security.md) | Secure your integration |

## Complete Examples

Working code for common scenarios.

### Authentication
| Example | Description |
|---------|-------------|
| [OAuth Setup](examples/oauth-setup.md) | User OAuth flow implementation |
| [Token Management](examples/token-management.md) | Refresh tokens, expiration handling |

### Basic Operations
| Example | Description |
|---------|-------------|
| [Send Message](examples/send-message.md) | Team Chat API message sending |
| [Chatbot Setup](examples/chatbot-setup.md) | Complete chatbot with webhooks |
| [List Channels](examples/channel-management.md) | Get user's channels |
| [Create Channel](examples/channel-management.md) | Create public/private channels |

### Interactive Features (Chatbot API)
| Example | Description |
|---------|-------------|
| [Button Actions](examples/button-actions.md) | Handle button clicks |
| [Form Submissions](examples/form-submissions.md) | Process form data |
| [Slash Commands](examples/slash-commands.md) | Create custom commands |
| [Dropdown Selects](examples/dropdown-selects.md) | Channel/member pickers |

### Advanced Integration
| Example | Description |
|---------|-------------|
| [LLM Integration](examples/llm-integration.md) | Integrate Claude/GPT |
| [Scheduled Alerts](examples/scheduled-alerts.md) | Cron + incoming webhooks |
| [Database Integration](examples/database-integration.md) | Store conversation state |
| [Multi-Step Workflows](examples/multi-step-workflows.md) | Complex user interactions |

## References

### API Documentation
| Reference | Description |
|-----------|-------------|
| [API Reference](references/api-reference.md) | Pointers and common endpoints |
| [Webhook Events](references/webhook-events.md) | Event types and handling checklist |
| [Message Cards](references/message-cards.md) | All card components |
| [Error Codes](references/error-codes.md) | Error handling guide |

### Sample Applications
| Reference | Description |
|-----------|-------------|
| [Sample Applications](references/samples.md) | Sample app index/notes |

### Field Guides
| Reference | Description |
|-----------|-------------|
| [JID Formats](references/jid-formats.md) | Understanding JID identifiers |
| [Scopes Reference](references/scopes.md) | Common scopes |
| [Rate Limits](references/rate-limits.md) | Throttling guidance |

## Troubleshooting

| Guide | Description |
|-------|-------------|
| [Common Issues](troubleshooting/common-issues.md) | Quick diagnostics and solutions |
| [OAuth Issues](troubleshooting/oauth-issues.md) | Authentication failures |
| [Webhook Issues](troubleshooting/webhook-issues.md) | Webhook debugging |
| [Message Issues](troubleshooting/message-issues.md) | Message sending problems |
| [Deployment Issues](troubleshooting/deployment-issues.md) | Production problems |

## Architecture Patterns

### Chatbot Lifecycle

```
User Action → Webhook → Process → Response
```

### LLM Integration Pattern

```
User Input → Chatbot receives → Call LLM → Send response
```

### Approval Workflow Pattern

```
Request → Send card with buttons → User clicks → Update status → Notify
```

## Common Use Cases

### Notifications
- CI/CD build notifications
- Server monitoring alerts
- Scheduled reports
- System health checks

### Workflows
- Approval requests
- Task assignment
- Status updates
- Form submissions

### Integrations
- LLM-powered assistants
- Database queries
- External API integration
- File/image sharing

### Automation
- Scheduled messages
- Auto-responses
- Data collection
- Report generation

## Resource Links

### Official Documentation
- **[Team Chat Docs](https://developers.zoom.us/docs/team-chat/)** - Official overview
- **[Chatbot Docs](https://developers.zoom.us/docs/team-chat/chatbot/extend/)** - Chatbot guide
- **[API Reference](https://developers.zoom.us/docs/api/rest/reference/chatbot/)** - REST API docs
- **[App Marketplace](https://marketplace.zoom.us/)** - Create and manage apps

### Sample Code
- **[Chatbot Quickstart](https://github.com/zoom/chatbot-nodejs-quickstart)** - Official tutorial
- **[Claude Chatbot](https://github.com/zoom/zoom-chatbot-claude-sample)** - AI integration
- **[Unsplash Chatbot](https://github.com/zoom/unsplash-chatbot)** - Image search bot
- **[ERP Chatbot](https://github.com/zoom/zoom-erp-chatbot-sample)** - Enterprise integration
- **[Task Manager](https://github.com/zoom/task-manager-sample)** - Full CRUD app

### Tools
- **[App Card Builder](https://appssdk.zoom.us/cardbuilder/)** - Visual card designer
- **[ngrok](https://ngrok.com/)** - Local webhook testing
- **[Postman](https://www.postman.com/)** - API testing

### Community
- **[Developer Forum](https://devforum.zoom.us/)** - Ask questions
- **[GitHub Discussions](https://github.com/zoom)** - Community support
- **[Developer Support](https://devsupport.zoom.us)** - Official support

## Documentation Status

### ✅ Complete
- Main skill.md entry point
- API Selection Guide
- Environment Setup
- Webhook Architecture
- Chatbot Setup Example (complete working code)
- Message Cards Reference
- Common Issues Troubleshooting

### 📝 Pending (High Priority)
- OAuth Setup Example
- Send Message Example
- Button Actions Example
- LLM Integration Example
- Webhook Events Reference
- API Reference
- Sample Applications Analysis

### 📋 Planned (Lower Priority)
- Form Submissions Example
- Channel Management Examples
- Database Integration Example
- Error Codes Reference
- Rate Limits Guide
- Deployment troubleshooting

## Getting Started Checklist

### For Team Chat API

- [ ] Read [API Selection Guide](concepts/api-selection.md)
- [ ] Complete [Environment Setup](concepts/environment-setup.md)
- [ ] Obtain Client ID, Client Secret
- [ ] Add required scopes
- [ ] Implement OAuth flow
- [ ] Send first message

### For Chatbot API

- [ ] Read [API Selection Guide](concepts/api-selection.md)
- [ ] Complete [Environment Setup](concepts/environment-setup.md)
- [ ] Obtain Client ID, Client Secret, Bot JID, Secret Token, Account ID
- [ ] Enable Team Chat in Features
- [ ] Configure Bot Endpoint URL and Slash Command
- [ ] Set up ngrok for local testing
- [ ] Implement webhook handler
- [ ] Send first chatbot message

## Version History

- **v1.0** (2026-02-09) - Initial comprehensive documentation
  - Core concepts (API selection, environment setup, webhooks)
  - Complete chatbot setup example
  - Message cards reference
  - Common issues troubleshooting

## Support

Use this SKILL.md as the navigation hub for Team Chat API selection, setup, examples, and troubleshooting.

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
