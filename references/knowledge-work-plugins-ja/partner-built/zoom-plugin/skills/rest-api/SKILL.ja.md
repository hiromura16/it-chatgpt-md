# REST API

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rest-api/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rest-api/SKILL.md`

## 定義情報

- 登録名　`build-zoom-rest-api-app`
- 用途　「Zoom REST API のリファレンススキル。エンドポイント選択、リソース管理パターン、OAuth 要件、率制限意識、API エラーデバッグが必要な場合は、API ベースのワークフローを選択した後に使用します。」
呼び出しの例
  - 「APIコール」
  - "reest api" は、
  - 「API はミーティングを作成」
  - 「API のミーティング」
  - 「APIリストミーティング」
  - 「api update meeting」の開催について
  - 「API 削除ミーティング」
  - 「ミーティングエンドポイント」
  - "/v2/meetings" の一覧
  - 「ユーザを創造する」
  - "zoom api" は、
  - 「apiエンドポイント」
  - "recordings api" の検索結果
  - "users api" は、
  - 「webinars api」の使い方
  - 「サーバー・ツー・サーバ・オース」
  - "account_credentials"
  - 「アカウントID」
  - 「無効なアクセストークン」
  - 「スコープが含まない」
  - 「アクセストークンが期限切れ」
  - 「webhook 検証」
  - クレジット
  - "download_url"


# /build-zoom-rest-api-app

決定的なサーバー側のZoomオートメーションとリソース管理のための背景参照。優先`plan-zoom-product`、`plan-zoom-integration`、または`debug-zoom`は、エンドポイントレベルの詳細については、ここでルートします。

# ZoomREST API

サーバ側の統合をZoom REST APIで構築するためのエキスパートガイド。このAPIは、会議、ユーザー、ウェビナー、録画、レポート、およびすべてのZoomプラットフォームリソースをプログラム的に管理するための600以上のエンドポイントを提供します。

**公式ドキュメント**: https://developers.zoom.us/api-hub/
**APIハブの参照**: https://developers.zoom.us/api-hub/meetings/
**OpenAPI のインベントリ**: `https://developers.zoom.us/api-hub/&lt;domain>/methods/endpoints.json`

## クイックリンク

**REST API をZoomする新しい? このパスに従ってください:**

1. [APIアーキテクチャ](concepts/api-architecture.md) - 基本URL、地域URL、 `me`キーワード、ID対UID、時間フォーマット
2. [認証フロー](concepts/authentication-flows.md) - OAuth の設定 (S2S, ユーザー, PKCE, デバイスコード)
3. [ミーティングURLと会議SDK](concepts/meeting-urls-and-sdk-joining.md) - 会議SDKで混合を中止する `join_url`
3. [会議のライフサイクル](examples/meeting-lifecycle.md) - 作成 → 更新 → 開始 → 終了 → webhooks で削除
4. [戦略の制限率](concepts/rate-limiting-strategy.md) - プランティア、ユーザー制限、リトライパターン

**参照:**
- [会議](references/meetings.md) - 会議CRUD、タイプ、設定
- [ユーザー](references/users.md) - ユーザープロビジョニングと管理
- [レコーディング](references/recordings.md) - クラウド録画アクセスとダウンロード
- [AIサービス](references/ai-services.md) - スクライブエンドポイント在庫と現在のAIサービスパス表面
- [グラフQLのキー](examples/graphql-queries.md) - 代替クエリAPI(ベータ)
- **統合インデックス** - このファイルで下のセクションを参照してください。

ほとんどのドメインファイル `references/` 公式APIハブに整列 `endpoints.json` 発明者。 方法/パスの発見のために真実のローカルソースとして、これらのファイルを扱います。

**問題がありますか?**
- プレッションライトチェックで開始 → [5分ランブック](RUNBOOK.md)
- 401 未承認 → [認証フロー](concepts/authentication-flows.md) (トークンの有効期限、スコープをチェック)
- 429 あまりにも多くのリクエスト → [戦略の制限率](concepts/rate-limiting-strategy.md)
- エラーコード → [よくあるエラー](troubleshooting/common-errors.md)
- 集合散布 → [よくある問題](troubleshooting/common-issues.md)
- Webhooksが到着しない → [Webhook サーバー](examples/webhook-server.md)
- フォーラム・デベロップドのFAQ → [フォーラムトップの質問](troubleshooting/forum-top-questions.md)
- トークン/スコープの失敗 → [トークン + スコープの Playbook](troubleshooting/token-scope-playbook.md)

**イベント主導の統合の構築**
- [Webhook サーバー](examples/webhook-server.md) - CRC 検証で Express.js サーバー
- [記録パイプライン](examples/recording-pipeline.md) - Webhookイベントによるオートダウンロード

## 最初の手順

### アクセストークンの取得(サーバー・ツー・サーバー OAuth)

``````text
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n 'CLIENT_ID:CLIENT_SECRET' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=ACCOUNT_ID"
``````

応答:
``````text
{
  "access_token": "eyJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "meeting:read meeting:write user:read"
}
``````

### 会議の作成

``````text
curl -X POST "https://api.zoom.us/v2/users/HOST_USER_ID/meetings" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Team Standup",
    "type": 2,
    "start_time": "2025-03-15T10:00:00Z",
    "duration": 30,
    "settings": {
      "join_before_host": false,
      "waiting_room": true
    }
  }'
``````

S2S OAuth では、パス内の明示的なホストユーザ ID または email を使用します。`me` は使用しないでください。

### ユーザをパジネーションでリストする

``````text
curl "https://api.zoom.us/v2/users?page_size=300&status=active" \
  -H "Authorization: Bearer ACCESS_TOKEN"
``````

## ベースURL

``````text
https://api.zoom.us/v2
``````

### 地域ベース URL

OAuth トークン応答の `api_url` フィールドは、ユーザーの領域を示します。 地域 URL を使用して、データ残留コンプライアンスを処理します。

| 地域別 | URL |
|--------|-----|
| グローバル (デフォルト) | `https://api.zoom.us/v2` |
| オーストラリア | `https://api-au.zoom.us/v2` |
| 日産新聞 | `https://api-ca.zoom.us/v2` |
| 欧州連合 | `https://api-eu.zoom.us/v2` |
| インド | `https://api-in.zoom.us/v2` |
| サウジアラビア | `https://api-sa.zoom.us/v2` |
| シンガポール | `https://api-sg.zoom.us/v2` |
| イギリス | `https://api-uk.zoom.us/v2` |
| アメリカ合衆国 | `https://api-us.zoom.us/v2` |

**注意:**`api_url`の値に関係なく、グローバルURL `https://api.zoom.us`を常に使用することができます。

## 主な機能

| 機能 | 説明 |
|---------|-------------|
| **会議運営** | 会議の作成、読み込み、更新、削除、完全スケジューリングコントロール |
| **ユーザープロビジョニング** | 自動ユーザのライフサイクル(作成、更新、非アクティブ化、削除) |
| **ウェビナーオペレーション** | ウェビナーCRUD、登録管理、パネリスト制御 |
| **クラウドレコーディング** | リスト、ダウンロード、ファイルタイプのフィルタリングで録画を削除 |
| **レポートと分析** | 利用報告、参加者データ、日次統計 |
| **チームチャット** | チャネル管理、メッセージング、チャットボット統合 |
| **Zoom電話** | コールマネジメント、ボイスメール、通話ルーティング |
| **Zoomルーム** | ルーム管理、装置制御、スケジューリング |
| **ウェビオック** | 100以上のイベントタイプにリアルタイムイベント通知 |
| **WebSockets** | 公的なエンドポイントなしで永続的なイベントのストリーミング |
| **グラフQL (ベータ)** | シングルエンドポイントの柔軟なクエリ `v3/graphql` |
| **AIコンパニオン** | 会議要約、成績表、AI生成コンテンツ |
| **AIサービス/Scribe** | ビルドプラットフォームJWT認証エンドポイントによるファイルとアーカイブの転写 |

## 前提条件

- Zoomアカウント(無料ティアには、低レート制限でAPIアクセスがあります)
- 登録されたアプリ [Zoomアプリマーケットプレイス](https://marketplace.zoom.us/)
- OAuth 認証 (サーバー・ツー・サーバー OAuth または ユーザー OAuth)
- ターゲットエンドポイントの適切なスコープ

> **認証のヘルプが必要ですか?** OAuth フローの実装を完了するための [zoom-oauth](../oauth/SKILL.ja.md) スキルを参照してください。

## 重要なゴッチャとベストプラクティス

### ⚠️ JWT アプリタイプが非推奨

JWTアプリタイプは非推奨です。**サーバー・ツー・サーバー OAuth** に移行します。これは、ビデオSDKで使用したJWTトークンシグネチャには影響しません。REST APIアクセス用のマーケットプレイス「JWT」アプリタイプのみです。

``````text
// OLD(JWTアプリタイプ - DEPRECATED)
const token = jwt.sign({ iss: apiKey, exp: expiry }, apiSecret);

// 新規 (サーバー・ツー・サーバ OAuth)
const token = await getServerToServerToken(accountId, clientId, clientSecret);
``````

### ✨ `me` キーワードルール

- **ユーザーレベルの OAuth アプリ** : 利用しない `me` ではなく、 `userId` (それ以外の場合: 無効なトークンエラー)
- **サーバー・ツー・サーバー OAuth アプリ** : 使用しない `me` — 実際のものを提供 `userId` または電子メール
- **口座レベルの OAuth アプリ** : どちらでも使えます `me` または `userId`

### ⚠️ミーティングIDとUUID - ダブルエンコーディング

`/` または `//` を含む UUID は、**二重 URL 符号化** でなければなりません。

``````text
// ユーザ名: /abc===
// 単一エンコード:%2Fabc%3D%3D
// 二重エンコード:%252Fabc%253D%253D ← 使用 これ

const uuid = '/abc==';
const encoded = encodeURIComponent(encodeURIComponent(uuid));
const url = `https://api.zoom.us/v2/meetings/${encoded}`;
``````

### ⚠️ タイムフォーマット

- `yyyy-MM-ddTHH:mm:ssZ` — **UTC 時刻** (注記) `Z` ふるい)
- `yyyy-MM-ddTHH:mm:ss` — **現地時間** (`Z` なし、 `timezone` フィールドを使用)
- 一部のレポート API は UTC のみ受け付けます。各エンドポイントの API リファレンスを確認してください。

### ⚠️ レート制限はアプリごとにカウントされます。

同じZoomアカウントのすべてのアプリ **シェア** レート制限。 1つの重アプリは、他の人に影響を与える可能性があります。 モニター `X-RateLimit-Remaining` ヘッダーは積極的に。

### ⚠️ ユーザの毎日の制限

ミーティング/ウェビナー作成/更新操作は**1 日あたりの 100 人**に限られます(00:00 UTCで応答)。 バルク操作を行うときに、異なるホストユーザー間での操作を配布します。

### ⚠️ URL のダウンロードは Auth を要求し、リダイレクトに従う

録画 `download_url` 値にはベアラートークン認証が必要で、リダイレクトされる可能性があります。リダイレクトを常にフォローしてください。

``````text
curl -L -H "Authorization: Bearer ACCESS_TOKEN" "https://zoom.us/rec/download/..."
``````

### ポーリングではなくWebhooksを使う

``````text
// DON'T: 毎分Poll (API クォータをwastes)
setInterval(() => getMeetings(), 60000);

// DO: リアルタイムでWebhookイベントを受信する
app.post('/webhook', (req, res) => {
  if (req.body.event === 'meeting.started') {
    handleMeetingStarted(req.body.payload);
  }
  res.status(200).send();
});
``````

> **Webhook セットアップの詳細:** 包括的なWebhook実装の [zoom-webhooks](../webhooks/SKILL.ja.md) スキルを参照してください。

## 完全なドキュメントライブラリ

こちらのスキルは、カテゴリー別にまとめた総合ガイドを含みます。

### コアコンセプト
- [APIアーキテクチャ](concepts/api-architecture.md) - REST デザイン、ベース URL、地方のルーティング、 `me` キーワード、ID 対 UUID、時間フォーマット
- [認証フロー](concepts/authentication-flows.md) - すべての OAuth フロー (S2S, ユーザー, PKCE, デバイスコード)
- [戦略の制限率](concepts/rate-limiting-strategy.md) - 計画、再試行パターン、要求キューイングによる制限

### 完全な例
- [会議のライフサイクル](examples/meeting-lifecycle.md) - 完全な作成 → 更新 → 開始 → 終了 → Webhook イベントでフローを削除
- [ユーザー管理](examples/user-management.md) - CRUD のユーザー、ページネーション、一括操作でリスト
- [記録パイプライン](examples/recording-pipeline.md) - Webhooks + API 経由で録画をダウンロード
- [Webhook サーバー](examples/webhook-server.md) - CRC検証とシグネチャ認証でExpress.jsサーバー
- [グラフQLのキー](examples/graphql-queries.md) - グラフQLのクエリ、変異、カーソルのペグネーション

### 問題への対処
- [よくあるエラー](troubleshooting/common-errors.md) - HTTP ステータスコード、Zoomエラーコード、エラー応答形式
- [よくある問題](troubleshooting/common-issues.md) - レート制限、トークンリフレッシュ、ペジネーション落とし穴、ゴッチャ

### リファレンス(全てのZoom APIドメインをカバーする39ファイル)

#### コア API
- [references/meetings.md](references/meetings.md) - 会議CRUD、タイプ、設定
- [references/users.md](references/users.md) - ユーザーのプロビジョニング、タイプ、スコープ
- [references/webinars.md](references/webinars.md) - ウェビナー管理、登録者
- [references/recordings.md](references/recordings.md) - クラウド録画アクセス
- [references/reports.md](references/reports.md) - 利用報告、分析
- [references/accounts.md](references/accounts.md) - 口座管理

#### コミュニケーション
- [references/team-chat.md](references/team-chat.md) - チームチャットメッセージング
- [references/chatbot.md](references/chatbot.md) - インタラクティブチャットボット
- [references/phone.md](references/phone.md) - Zoom電話
- [references/mail.md](references/mail.md) - Zoomメール
- [references/calendar.md](references/calendar.md) - Zoomカレンダー

#### インフラ
- [references/rooms.md](references/rooms.md) - Zoomルーム
- [references/scim2.md](references/scim2.md) - SCIM 2.0 のプロビジョニング API
- [references/rate-limits.md](references/rate-limits.md) - レート制限の詳細
- [references/qss.md](references/qss.md) - サービスサブスクリプションの品質

#### アドバンスト
- [references/graphql.md](references/graphql.md) - グラフQL API (ベータ版)
- [references/ai-companion.md](references/ai-companion.md) - AI機能
- [references/authentication.md](references/authentication.md) - Auth リファレンス
- [references/openapi.md](references/openapi.md) - OpenAPI 仕様、郵便利用者、コード生成

#### 追加 API ドメイン
- [references/events.md](references/events.md) - イベントおよびイベントプラットフォームAPI
- [references/scheduler.md](references/scheduler.md) - ZoomスケジューラAPI
- [references/tasks.md](references/tasks.md) - タスク API
- [references/whiteboard.md](references/whiteboard.md) - ホワイトボード API
- [references/video-management.md](references/video-management.md) - ビデオ管理 API
- [references/video-sdk-api.md](references/video-sdk-api.md) - ビデオSDK REST API
- [references/marketplace-apps.md](references/marketplace-apps.md) - マーケットプレイスアプリ管理
- [references/commerce.md](references/commerce.md) - 取引と課金API
- [references/contact-center.md](references/contact-center.md) - コンタクトセンターAPI
- [references/quality-management.md](references/quality-management.md) - 品質管理 API
- [references/workforce-management.md](references/workforce-management.md) - 労働力管理 API
- [references/healthcare.md](references/healthcare.md) - ヘルスケア API
- [references/auto-dialer.md](references/auto-dialer.md) - 自動ダイヤルAPI
- [references/number-management.md](references/number-management.md) - 数値管理 API
- [references/revenue-accelerator.md](references/revenue-accelerator.md) - 収益アクセラレータ API
- [references/virtual-agent.md](references/virtual-agent.md) - 仮想エージェント API
- [references/cobrowse-sdk-api.md](references/cobrowse-sdk-api.md) - 共同利用SDK API
- [references/crc.md](references/crc.md) - クラウドルームコネクターAPI
- [references/clips.md](references/clips.md) - クリップ API
- [references/zoom-docs.md](references/zoom-docs.md) - Zoomドキュメントとソースの参照

## サンプルリポジトリ

### 公式(Zoom)

| 種類 | リポジトリ |
|------|------------|
| OAuth サンプル | [oauth-sample-app](https://github.com/zoom/oauth-sample-app) |
| S2S OAuthスターター | [server-to-server-oauth-starter-api](https://github.com/zoom/server-to-server-oauth-starter-api) |
| ユーザー OAuth | [user-level-oauth-starter](https://github.com/zoom/user-level-oauth-starter) |
| S2Sトークン | [server-to-server-oauth-token](https://github.com/zoom/server-to-server-oauth-token) |
| リベット図書館 | [rivet-javascript](https://github.com/zoom/rivet-javascript) |
| WebSocket サンプル | [websocket-js-sample](https://github.com/zoom/websocket-js-sample) |
| Webhook サンプル | [webhook-sample-node.js の使い方](https://github.com/zoom/webhook-sample-node.js) |
| python S2Sの特長 | [server-to-server-python-sample](https://github.com/zoom/server-to-server-python-sample) |

## 参考資料

- **API リファレンス**: https://developers.zoom.us/api-hub/
- **グラフQLの運動場**: https://nws.zoom.us/graphql/playground
- **ポストマンコレクション**: https://marketplace.zoom.us/docs/api-reference/postman
- **開発者フォーラム**: https://devforum.zoom.us/
- **変更履歴**: https://developers.zoom.us/changelog/
- **ステータスページ**: https://status.zoom.us/

---

**助けを必要として下さいか。** 統合インデックスセクションで、完全なナビゲーションが始まります。

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

## クイックスタートパス

**ZoomREST API に新しい場合は、次の手順を実行します。**

1. **プレッションライトチェックを最初に実行する** → [RUNBOOK.md](RUNBOOK.md)

2. **APIの設計を理解する** → [concepts/api-architecture.md](concepts/api-architecture.md)
   - ベースURL、地域エンドポイント、 `me`キーワードルール
   - ミーティングIDとUUID、ダブルエンコーディング、時間フォーマット

3. **認証の設定** → [concepts/authentication-flows.md](concepts/authentication-flows.md)
   - Server-to-Server OAuth (バックエンドの自動化)
   - PKCE でユーザー OAuth (ユーザ・フェーシング・アプリ)
   - 十字参照: [zoom-oauth](../oauth/SKILL.ja.md)

4. **初めてのミーティングを作成** → [examples/meeting-lifecycle.md](examples/meeting-lifecycle.md)
   - カールとNode.jsのフルCRUD例
   - Webhookイベントの統合

5. **ハンドル率の限界** → [concepts/rate-limiting-strategy.md](concepts/rate-limiting-strategy.md)
   - プランベースの制限、リトライパターン、リクエストキューイング

6. **webhooks の設定** → [examples/webhook-server.md](examples/webhook-server.md)
   - CRC検証、シグネチャ検証、イベントハンドリング

7. **トラブルシュート問題** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - トークンリフレッシュ、パジネーション落とし穴、一般的なコツ

---

## ドキュメント構造

``````text
rest-api/
├──SKILL.md # 主力の概要+クイックスタート
├──SKILL.md # このファイル - ナビゲーションガイド
│
├──コンセプト/ # コアアーキテクチャの概念
│ ├── api-architecture.md # REST デザイン、URL、ID、時間フォーマット
│ ├──認証フロー.md # OAuth フロー(S2S、ユーザー、PKCE、デバイス)
│ └──レート・リミット・ストラテジー.md # プラン、リトライ、キューイングによる制限
│
├──例/ # 完全な作業コード
│ ├── ミーティング・ライフサイクル・マインド # Create→Update→Start→End→Delete
│ ├── ユーザー管理.md # クラウドユーザー、パジネーション、一括オプス
│ ├──レコーディング・パイプライン・Md # Webhooks で録画をダウンロード
│ ├── webhook-server.md # Express.js CRC + 署名検証
│ └── graphql-queries.md # GraphQL のクエリ、変異、ペグネーション
│
├──トラブルシューティング/ #問題解決
│ ├── Common-errors.md # HTTP コード、Zoomエラーコード表
│ └── 共通点.md # レート制限、トークン、パジネーション落とし穴
│
└──参照/39ドメイン固有の参照ファイル
    ├── 認証.md # Auth メソッド参照
    ├──会議。md # ミーティングエンドポイント
    ├── user.md # ユーザー管理エンドポイント
    ├── webinars.md # Webinarエンドポイント
    ├──レコーディング。md #クラウド録画エンドポイント
    ├──レポート.md # レポート&分析
    ├──アカウント管理
    ├── レート・リムツム # 料金制限 詳細
    ├── graphql.md # GraphQL API (beta) の使い方
    ├── zoom-team-chat.md # チームチャットメッセージング
    ├──チャットボット.md #チャットボットの統合
    ├── 電話.md #Zoom電話
    ├── お部屋。md #Zoomルーム
    ├──カレンダー。md #Zoomカレンダー
    ├──メール。md #Zoomメール
    ├──AIが特徴のai-companion.md #AI
    ├── openapi.md # OpenAPI 仕様
    ├──qss.md # サービスの質
    ├──コンタクトセンター・Md #コンタクトセンター
    ├──イベント。md #Zoomイベント
    ├── ホワイトボード。md # ホワイトボード
    ├──クリップ。md #Zoomクリップ
    ├──スケジューラ・ムド #スケジューラー
    ├──Scim2.md #SCIM 2.0 の使い方
    ├──マーケットプレイスアプリのMd # アプリ管理
    ├──Zoom動画-sdk-api.md #ビデオSDK REST
    └──・・・(39 合計ファイル)
``````

---

## 使用事例

### 会議の作成と管理をしたい
1. [APIアーキテクチャ](concepts/api-architecture.md) - ベースURL、時間フォーマット
2. [会議のライフサイクル](examples/meeting-lifecycle.md) - フルCRUD + Webhookイベント
3. [会議の参照](references/meetings.md) - すべてのエンドポイント、タイプ、設定

### プログラマティックにユーザーを管理する
1. [ユーザー管理](examples/user-management.md) - クラウド、パジネーション、バルクオプス
2. [ユーザの参照](references/users.md) - エンドポイント、ユーザータイプ、スコープ

### 録画を自動的にダウンロードしたい
1. [記録パイプライン](examples/recording-pipeline.md) - Webhook-triggeredダウンロード
2. [記録の参照](references/recordings.md) - ファイルの種類、ダウンロード

### リアルタイムイベントを受け取りたい
1. [Webhook サーバー](examples/webhook-server.md) - CRC検証、シグネチャチェック
2. 相互参照: [zoom-webhooks](../webhooks/SKILL.ja.md) 包括的な webhook ドキュメント
3. 相互参照: [zoom-websockets](../websockets/SKILL.ja.md) WebSocket イベント

### REST ではなく GraphQL を使う
1. [グラフQLのキー](examples/graphql-queries.md) - 四輪、変異、ペジネーション
2. [GraphQL リファレンス](references/graphql.md) - 利用可能なエンティティティ、スコープ、レート制限

### 認証を設定したい
1. [認証フロー](concepts/authentication-flows.md) - すべての OAuth メソッド
2. 相互参照: [zoom-oauth](../oauth/SKILL.ja.md) 全 OAuth 実装

### レート制限を打つ
1. [戦略の制限率](concepts/rate-limiting-strategy.md) - 計画、戦略による制限
2. [レート制限参照](references/rate-limits.md) - 詳細な表
3. [よくある問題](troubleshooting/common-issues.md) - 実用的なソリューション

### エラーが出ている
1. [よくあるエラー](troubleshooting/common-errors.md) - エラーコード表
2. [よくある問題](troubleshooting/common-issues.md) - 診断ワークフロー

### Webinars をビルドしたい
1. [ウェビナー参照](references/webinars.md) - エンドポイント、タイプ、登録者
2. [会議のライフサイクル](examples/meeting-lifecycle.md) - 類似パターンが適用

### Zoom電話を連携したい
1. [電話参照](references/phone.md) - 電話 API エンドポイント
2. [戦略の制限率](concepts/rate-limiting-strategy.md) - 別の電話速度制限

---

## 重要な文書

### 1. APIアーキテクチャ(FOUNDATION)
[concepts/api-architecture.md](concepts/api-architecture.md)

API 呼び出しを行う前に、エッセンシャル知識:
- ベースURLと地域エンドポイント
- `me` キーワードルール(アプリの種類ごとに異なる)
- ミーティングIDとUUIDのダブルエンコーディング
- ISO 8601 のタイムフォーマット(UTC とローカル)
- URL認証のダウンロード

### 2. レート制限戦略(MOSTコンモン生産ISSUE)
[concepts/rate-limiting-strategy.md](concepts/rate-limiting-strategy.md)

レート制限は、すべてのアプリ間で共有されるアカウントです。
- 自由:4/secライト、2/sec媒体、1/sec重
- 長: 30/sec のライト、20/sec 媒体、10/sec 重く
- 業務用+:80/sec 照明、60/sec 中、40/sec 重
- ユーザ: 1日あたりの100の会合の作成/更新

### 3. 会議のライフサイクル(MOSTの共通のTASK)
[examples/meeting-lifecycle.md](examples/meeting-lifecycle.md)

完全なCRUDとWebhookの統合 — パターンほとんどの開発者は最初に必要です。

---

## 主要学習

### 重要な発見:

1. **JWTアプリタイプは非推奨** — Server-to-Server OAuth を使用する
   - マーケットプレイスのJWT *appタイプ*は、JWTトークン署名ではなく非推奨です。
   - 参照: [認証フロー](concepts/authentication-flows.md)

2. **`me` キーワードは、アプリタイプによって異なる動作をします。**
   - ユーザー OAuth: 利用しない `me`
   - S2S OAuth: 使用しないで `me`
   - 参照: [APIアーキテクチャ](concepts/api-architecture.md)

3. **レート制限はnuanced(単一のグローバルルールを想定しない)**
   - エンドポイントによって制限が異なるため、 account/app/user レベルで強制的に強制される可能性があります。
   - クォータスをアカウント全体で共有し、バックオフを実行できる限り扱います
   - モニターレート制限応答ヘッダー(例1`X-RateLimit-Remaining`)
   - 参照: [戦略の制限率](concepts/rate-limiting-strategy.md)

4. **100 ミーティングは 1 日あたりのユーザーごとに作成されます**
   - これは、レート制限に関連しないハードパーユーザー制限です
   - ホストユーザー間で一括操作を配信
   - 参照: [戦略の制限率](concepts/rate-limiting-strategy.md)

5. **UUID の二重エンコーディングは特定の UUID のために要求されます**
   - UUIDs が起動 `/` または含まれている `//` 二重刻印されなければなりません
   - 参照: [APIアーキテクチャ](concepts/api-architecture.md)

6. **パージネーション: `next_page_token` ではなく `page_number` を使う**
   - `page_number` 遺産であり、フェーズアウトされる
   - `next_page_token` 推奨されるアプローチ
   - 参照: [よくある問題](troubleshooting/common-issues.md)

7. **グラフQLは `/v3/graphql`、`/v2/` ではなく**
   - シングルエンドポイント、カーソルベースのペグネーション
   - レート制限はフィールドごとに適用されます(各フィールド = 1 REST 等価)
   - 参照: [グラフQLのキー](examples/graphql-queries.md)

---

## 早見表

### 「401 不正承認」
→ [認証フロー](concepts/authentication-flows.md) - トークンが期限切れまたは誤ったスコープ

### 「429 戸数のリクエスト」
→ [戦略の制限率](concepts/rate-limiting-strategy.md) - リセット時間用のヘッダーをチェックする

### userId を使用したときに「無効トークン」
→ [APIアーキテクチャ](concepts/api-architecture.md) - ユーザー OAuth アプリケーションを使用する必要があります。 `me`

### 「結果をどのように浸透させるのか」
→ [よくある問題](troubleshooting/common-issues.md) - 利用 `next_page_token`

### 「Webhooksが到着しない」
→ [Webhook サーバー](examples/webhook-server.md) - CRC 検証が必要です

### 「ダウンロードの録画が失敗」
→ [記録パイプライン](examples/recording-pipeline.md) - ベアラー・オース + リダイレクトに従う

### 「会議の仕組みは?」
→ [会議のライフサイクル](examples/meeting-lifecycle.md) - 完全な作業例

---

## 関連スキル

| スキル | いつ使うか |
|-------|----------|
| [zoom-oauth](../oauth/SKILL.ja.md) | OAuth フローの実装、トークン管理 |
| [zoom-webhooks](../webhooks/SKILL.ja.md) | ディープ・ウェブホークの実装、イベントカタログ |
| [zoom-websockets](../websockets/SKILL.ja.md) | WebSocketイベントストリーミング |
| [zoom-general](../general/SKILL.ja.md) | 異物パターン、コミュニティの再利用 |

---

**ZoomREST API v2 (current) と GraphQL v3 (beta) に基づく**

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-rest-api-app
description: "Reference skill for Zoom REST API. Use after choosing an API-based workflow when you need endpoint selection, resource-management patterns, OAuth requirements, rate-limit awareness, or API error debugging."
triggers:
  - "api call"
  - "rest api"
  - "api create meeting"
  - "api get meeting"
  - "api list meetings"
  - "api update meeting"
  - "api delete meeting"
  - "meeting endpoint"
  - "/v2/meetings"
  - "create user"
  - "zoom api"
  - "api endpoint"
  - "recordings api"
  - "users api"
  - "webinars api"
  - "server-to-server oauth"
  - "account_credentials"
  - "account id"
  - "invalid access token"
  - "does not contain scopes"
  - "access token is expired"
  - "webhook verification"
  - "crc"
  - "download_url"
---

# /build-zoom-rest-api-app

Background reference for deterministic server-side Zoom automation and resource management. Prefer `plan-zoom-product`, `plan-zoom-integration`, or `debug-zoom` first, then route here for endpoint-level detail.

# Zoom REST API

Expert guidance for building server-side integrations with the Zoom REST API. This API provides 600+ endpoints for managing meetings, users, webinars, recordings, reports, and all Zoom platform resources programmatically.

**Official Documentation**: https://developers.zoom.us/api-hub/
**API Hub Reference**: https://developers.zoom.us/api-hub/meetings/
**OpenAPI Inventories**: `https://developers.zoom.us/api-hub/<domain>/methods/endpoints.json`

## Quick Links

**New to Zoom REST API? Follow this path:**

1. **[API Architecture](concepts/api-architecture.md)** - Base URLs, regional URLs, `me` keyword, ID vs UUID, time formats
2. **[Authentication Flows](concepts/authentication-flows.md)** - OAuth setup (S2S, User, PKCE, Device Code)
3. **[Meeting URLs vs Meeting SDK](concepts/meeting-urls-and-sdk-joining.md)** - Stop mixing `join_url` with Meeting SDK
3. **[Meeting Lifecycle](examples/meeting-lifecycle.md)** - Create → Update → Start → End → Delete with webhooks
4. **[Rate Limiting Strategy](concepts/rate-limiting-strategy.md)** - Plan tiers, per-user limits, retry patterns

**Reference:**
- **[Meetings](references/meetings.md)** - Meeting CRUD, types, settings
- **[Users](references/users.md)** - User provisioning and management
- **[Recordings](references/recordings.md)** - Cloud recording access and download
- **[AI Services](references/ai-services.md)** - Scribe endpoint inventory and current AI Services path surface
- **[GraphQL Queries](examples/graphql-queries.md)** - Alternative query API (beta)
- **Integrated Index** - see the section below in this file

Most domain files under `references/` are aligned to the official API Hub `endpoints.json` inventories. Treat those files as the local source of truth for method/path discovery.

**Having issues?**
- Start with preflight checks → [5-Minute Runbook](RUNBOOK.md)
- 401 Unauthorized → [Authentication Flows](concepts/authentication-flows.md) (check token expiry, scopes)
- 429 Too Many Requests → [Rate Limiting Strategy](concepts/rate-limiting-strategy.md)
- Error codes → [Common Errors](troubleshooting/common-errors.md)
- Pagination confusion → [Common Issues](troubleshooting/common-issues.md)
- Webhooks not arriving → [Webhook Server](examples/webhook-server.md)
- Forum-derived FAQs → [Forum Top Questions](troubleshooting/forum-top-questions.md)
- Token/scope failures → [Token + Scope Playbook](troubleshooting/token-scope-playbook.md)

**Building event-driven integrations?**
- [Webhook Server](examples/webhook-server.md) - Express.js server with CRC validation
- [Recording Pipeline](examples/recording-pipeline.md) - Auto-download via webhook events

## Quick Start

### Get an Access Token (Server-to-Server OAuth)

```bash
curl -X POST "https://zoom.us/oauth/token" \
  -H "Authorization: Basic $(echo -n 'CLIENT_ID:CLIENT_SECRET' | base64)" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "grant_type=account_credentials&account_id=ACCOUNT_ID"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiJ9...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "meeting:read meeting:write user:read"
}
```

### Create a Meeting

```bash
curl -X POST "https://api.zoom.us/v2/users/HOST_USER_ID/meetings" \
  -H "Authorization: Bearer ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "topic": "Team Standup",
    "type": 2,
    "start_time": "2025-03-15T10:00:00Z",
    "duration": 30,
    "settings": {
      "join_before_host": false,
      "waiting_room": true
    }
  }'
```

For S2S OAuth, use an explicit host user ID or email in the path. Do not use `me`.

### List Users with Pagination

```bash
curl "https://api.zoom.us/v2/users?page_size=300&status=active" \
  -H "Authorization: Bearer ACCESS_TOKEN"
```

## Base URL

```
https://api.zoom.us/v2
```

### Regional Base URLs

The `api_url` field in OAuth token responses indicates the user's region. Use regional URLs for data residency compliance:

| Region | URL |
|--------|-----|
| Global (default) | `https://api.zoom.us/v2` |
| Australia | `https://api-au.zoom.us/v2` |
| Canada | `https://api-ca.zoom.us/v2` |
| European Union | `https://api-eu.zoom.us/v2` |
| India | `https://api-in.zoom.us/v2` |
| Saudi Arabia | `https://api-sa.zoom.us/v2` |
| Singapore | `https://api-sg.zoom.us/v2` |
| United Kingdom | `https://api-uk.zoom.us/v2` |
| United States | `https://api-us.zoom.us/v2` |

**Note:** You can always use the global URL `https://api.zoom.us` regardless of the `api_url` value.

## Key Features

| Feature | Description |
|---------|-------------|
| **Meeting Management** | Create, read, update, delete meetings with full scheduling control |
| **User Provisioning** | Automated user lifecycle (create, update, deactivate, delete) |
| **Webinar Operations** | Webinar CRUD, registrant management, panelist control |
| **Cloud Recordings** | List, download, delete recordings with file-type filtering |
| **Reports & Analytics** | Usage reports, participant data, daily statistics |
| **Team Chat** | Channel management, messaging, chatbot integration |
| **Zoom Phone** | Call management, voicemail, call routing |
| **Zoom Rooms** | Room management, device control, scheduling |
| **Webhooks** | Real-time event notifications for 100+ event types |
| **WebSockets** | Persistent event streaming without public endpoints |
| **GraphQL (Beta)** | Single-endpoint flexible queries at `v3/graphql` |
| **AI Companion** | Meeting summaries, transcripts, AI-generated content |
| **AI Services / Scribe** | File and archive transcription via Build-platform JWT-authenticated endpoints |

## Prerequisites

- Zoom account (Free tier has API access with lower rate limits)
- App registered on [Zoom App Marketplace](https://marketplace.zoom.us/)
- OAuth credentials (Server-to-Server OAuth or User OAuth)
- Appropriate scopes for target endpoints

> **Need help with authentication?** See the **[zoom-oauth](../oauth/SKILL.md)** skill for complete OAuth flow implementation.

## Critical Gotchas and Best Practices

### ⚠️ JWT App Type is Deprecated

The JWT app type is deprecated. Migrate to **Server-to-Server OAuth**. This does NOT affect JWT token signatures used in Video SDK — only the Marketplace "JWT" app type for REST API access.

```javascript
// OLD (JWT app type - DEPRECATED)
const token = jwt.sign({ iss: apiKey, exp: expiry }, apiSecret);

// NEW (Server-to-Server OAuth)
const token = await getServerToServerToken(accountId, clientId, clientSecret);
```

### ⚠️ The `me` Keyword Rules

- **User-level OAuth apps**: MUST use `me` instead of `userId` (otherwise: invalid token error)
- **Server-to-Server OAuth apps**: MUST NOT use `me` — provide the actual `userId` or email
- **Account-level OAuth apps**: Can use either `me` or `userId`

### ⚠️ Meeting ID vs UUID — Double Encoding

UUIDs that begin with `/` or contain `//` must be **double URL-encoded**:

```javascript
// UUID: /abc==
// Single encode: %2Fabc%3D%3D
// Double encode: %252Fabc%253D%253D  ← USE THIS

const uuid = '/abc==';
const encoded = encodeURIComponent(encodeURIComponent(uuid));
const url = `https://api.zoom.us/v2/meetings/${encoded}`;
```

### ⚠️ Time Formats

- `yyyy-MM-ddTHH:mm:ssZ` — **UTC time** (note the `Z` suffix)
- `yyyy-MM-ddTHH:mm:ss` — **Local time** (no `Z`, uses `timezone` field)
- Some report APIs only accept UTC. Check the API reference for each endpoint.

### ⚠️ Rate Limits Are Per-Account, Not Per-App

All apps on the same Zoom account **share** rate limits. One heavy app can impact others. Monitor `X-RateLimit-Remaining` headers proactively.

### ⚠️ Per-User Daily Limits

Meeting/Webinar create/update operations are limited to **100 per day per user** (resets at 00:00 UTC). Distribute operations across different host users when doing bulk operations.

### ⚠️ Download URLs Require Auth and Follow Redirects

Recording `download_url` values require Bearer token authentication and may redirect. Always follow redirects:

```bash
curl -L -H "Authorization: Bearer ACCESS_TOKEN" "https://zoom.us/rec/download/..."
```

### Use Webhooks Instead of Polling

```javascript
// DON'T: Poll every minute (wastes API quota)
setInterval(() => getMeetings(), 60000);

// DO: Receive webhook events in real-time
app.post('/webhook', (req, res) => {
  if (req.body.event === 'meeting.started') {
    handleMeetingStarted(req.body.payload);
  }
  res.status(200).send();
});
```

> **Webhook setup details:** See the **[zoom-webhooks](../webhooks/SKILL.md)** skill for comprehensive webhook implementation.

## Complete Documentation Library

This skill includes comprehensive guides organized by category:

### Core Concepts
- **[API Architecture](concepts/api-architecture.md)** - REST design, base URLs, regional routing, `me` keyword, ID vs UUID, time formats
- **[Authentication Flows](concepts/authentication-flows.md)** - All OAuth flows (S2S, User, PKCE, Device Code)
- **[Rate Limiting Strategy](concepts/rate-limiting-strategy.md)** - Limits by plan, retry patterns, request queuing

### Complete Examples
- **[Meeting Lifecycle](examples/meeting-lifecycle.md)** - Full Create → Update → Start → End → Delete flow with webhook events
- **[User Management](examples/user-management.md)** - CRUD users, list with pagination, bulk operations
- **[Recording Pipeline](examples/recording-pipeline.md)** - Download recordings via webhooks + API
- **[Webhook Server](examples/webhook-server.md)** - Express.js server with CRC validation and signature verification
- **[GraphQL Queries](examples/graphql-queries.md)** - GraphQL queries, mutations, cursor pagination

### Troubleshooting
- **[Common Errors](troubleshooting/common-errors.md)** - HTTP status codes, Zoom error codes, error response formats
- **[Common Issues](troubleshooting/common-issues.md)** - Rate limits, token refresh, pagination pitfalls, gotchas

### References (39 files covering all Zoom API domains)

#### Core APIs
- **[references/meetings.md](references/meetings.md)** - Meeting CRUD, types, settings
- **[references/users.md](references/users.md)** - User provisioning, types, scopes
- **[references/webinars.md](references/webinars.md)** - Webinar management, registrants
- **[references/recordings.md](references/recordings.md)** - Cloud recording access
- **[references/reports.md](references/reports.md)** - Usage reports, analytics
- **[references/accounts.md](references/accounts.md)** - Account management

#### Communication
- **[references/team-chat.md](references/team-chat.md)** - Team Chat messaging
- **[references/chatbot.md](references/chatbot.md)** - Interactive chatbots
- **[references/phone.md](references/phone.md)** - Zoom Phone
- **[references/mail.md](references/mail.md)** - Zoom Mail
- **[references/calendar.md](references/calendar.md)** - Zoom Calendar

#### Infrastructure
- **[references/rooms.md](references/rooms.md)** - Zoom Rooms
- **[references/scim2.md](references/scim2.md)** - SCIM 2.0 provisioning APIs
- **[references/rate-limits.md](references/rate-limits.md)** - Rate limit details
- **[references/qss.md](references/qss.md)** - Quality of Service Subscription

#### Advanced
- **[references/graphql.md](references/graphql.md)** - GraphQL API (beta)
- **[references/ai-companion.md](references/ai-companion.md)** - AI features
- **[references/authentication.md](references/authentication.md)** - Auth reference
- **[references/openapi.md](references/openapi.md)** - OpenAPI specs, Postman, code generation

#### Additional API Domains
- **[references/events.md](references/events.md)** - Events and event platform APIs
- **[references/scheduler.md](references/scheduler.md)** - Zoom Scheduler APIs
- **[references/tasks.md](references/tasks.md)** - Tasks APIs
- **[references/whiteboard.md](references/whiteboard.md)** - Whiteboard APIs
- **[references/video-management.md](references/video-management.md)** - Video management APIs
- **[references/video-sdk-api.md](references/video-sdk-api.md)** - Video SDK REST APIs
- **[references/marketplace-apps.md](references/marketplace-apps.md)** - Marketplace app management
- **[references/commerce.md](references/commerce.md)** - Commerce and billing APIs
- **[references/contact-center.md](references/contact-center.md)** - Contact Center APIs
- **[references/quality-management.md](references/quality-management.md)** - Quality management APIs
- **[references/workforce-management.md](references/workforce-management.md)** - Workforce management APIs
- **[references/healthcare.md](references/healthcare.md)** - Healthcare APIs
- **[references/auto-dialer.md](references/auto-dialer.md)** - Auto dialer APIs
- **[references/number-management.md](references/number-management.md)** - Number management APIs
- **[references/revenue-accelerator.md](references/revenue-accelerator.md)** - Revenue Accelerator APIs
- **[references/virtual-agent.md](references/virtual-agent.md)** - Virtual Agent APIs
- **[references/cobrowse-sdk-api.md](references/cobrowse-sdk-api.md)** - Cobrowse SDK APIs
- **[references/crc.md](references/crc.md)** - Cloud Room Connector APIs
- **[references/clips.md](references/clips.md)** - Clips APIs
- **[references/zoom-docs.md](references/zoom-docs.md)** - Zoom docs and source references

## Sample Repositories

### Official (by Zoom)

| Type | Repository |
|------|------------|
| OAuth Sample | [oauth-sample-app](https://github.com/zoom/oauth-sample-app) |
| S2S OAuth Starter | [server-to-server-oauth-starter-api](https://github.com/zoom/server-to-server-oauth-starter-api) |
| User OAuth | [user-level-oauth-starter](https://github.com/zoom/user-level-oauth-starter) |
| S2S Token | [server-to-server-oauth-token](https://github.com/zoom/server-to-server-oauth-token) |
| Rivet Library | [rivet-javascript](https://github.com/zoom/rivet-javascript) |
| WebSocket Sample | [websocket-js-sample](https://github.com/zoom/websocket-js-sample) |
| Webhook Sample | [webhook-sample-node.js](https://github.com/zoom/webhook-sample-node.js) |
| Python S2S | [server-to-server-python-sample](https://github.com/zoom/server-to-server-python-sample) |

## Resources

- **API Reference**: https://developers.zoom.us/api-hub/
- **GraphQL Playground**: https://nws.zoom.us/graphql/playground
- **Postman Collection**: https://marketplace.zoom.us/docs/api-reference/postman
- **Developer Forum**: https://devforum.zoom.us/
- **Changelog**: https://developers.zoom.us/changelog/
- **Status Page**: https://status.zoom.us/

---

**Need help?** Start with Integrated Index section below for complete navigation.

---

## Integrated Index

_This section was migrated from `SKILL.md`._

## Quick Start Path

**If you're new to the Zoom REST API, follow this order:**

1. **Run preflight checks first** → [RUNBOOK.md](RUNBOOK.md)

2. **Understand the API design** → [concepts/api-architecture.md](concepts/api-architecture.md)
   - Base URLs, regional endpoints, `me` keyword rules
   - Meeting ID vs UUID, double-encoding, time formats

3. **Set up authentication** → [concepts/authentication-flows.md](concepts/authentication-flows.md)
   - Server-to-Server OAuth (backend automation)
   - User OAuth with PKCE (user-facing apps)
   - Cross-reference: [zoom-oauth](../oauth/SKILL.md)

4. **Create your first meeting** → [examples/meeting-lifecycle.md](examples/meeting-lifecycle.md)
   - Full CRUD with curl and Node.js examples
   - Webhook event integration

5. **Handle rate limits** → [concepts/rate-limiting-strategy.md](concepts/rate-limiting-strategy.md)
   - Plan-based limits, retry patterns, request queuing

6. **Set up webhooks** → [examples/webhook-server.md](examples/webhook-server.md)
   - CRC validation, signature verification, event handling

7. **Troubleshoot issues** → [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - Token refresh, pagination pitfalls, common gotchas

---

## Documentation Structure

```
rest-api/
├── SKILL.md                              # Main skill overview + quick start
├── SKILL.md                              # This file - navigation guide
│
├── concepts/                             # Core architectural concepts
│   ├── api-architecture.md              # REST design, URLs, IDs, time formats
│   ├── authentication-flows.md          # OAuth flows (S2S, User, PKCE, Device)
│   └── rate-limiting-strategy.md        # Limits by plan, retry, queuing
│
├── examples/                             # Complete working code
│   ├── meeting-lifecycle.md             # Create→Update→Start→End→Delete
│   ├── user-management.md              # CRUD users, pagination, bulk ops
│   ├── recording-pipeline.md           # Download recordings via webhooks
│   ├── webhook-server.md               # Express.js CRC + signature verification
│   └── graphql-queries.md              # GraphQL queries, mutations, pagination
│
├── troubleshooting/                      # Problem solving
│   ├── common-errors.md                # HTTP codes, Zoom error codes table
│   └── common-issues.md               # Rate limits, tokens, pagination pitfalls
│
└── references/                           # 39 domain-specific reference files
    ├── authentication.md                # Auth methods reference
    ├── meetings.md                      # Meeting endpoints
    ├── users.md                         # User management endpoints
    ├── webinars.md                      # Webinar endpoints
    ├── recordings.md                    # Cloud recording endpoints
    ├── reports.md                       # Reports & analytics
    ├── accounts.md                      # Account management
    ├── rate-limits.md                   # Rate limit details
    ├── graphql.md                       # GraphQL API (beta)
    ├── zoom-team-chat.md                     # Team Chat messaging
    ├── chatbot.md                       # Chatbot integration
    ├── phone.md                         # Zoom Phone
    ├── rooms.md                         # Zoom Rooms
    ├── calendar.md                      # Zoom Calendar
    ├── mail.md                          # Zoom Mail
    ├── ai-companion.md                  # AI features
    ├── openapi.md                       # OpenAPI specs
    ├── qss.md                           # Quality of Service
    ├── contact-center.md                # Contact Center
    ├── events.md                        # Zoom Events
    ├── whiteboard.md                    # Whiteboard
    ├── clips.md                         # Zoom Clips
    ├── scheduler.md                     # Scheduler
    ├── scim2.md                         # SCIM 2.0
    ├── marketplace-apps.md              # App management
    ├── zoom-video-sdk-api.md                 # Video SDK REST
    └── ... (39 total files)
```

---

## By Use Case

### I want to create and manage meetings
1. [API Architecture](concepts/api-architecture.md) - Base URL, time formats
2. [Meeting Lifecycle](examples/meeting-lifecycle.md) - Full CRUD + webhook events
3. [Meetings Reference](references/meetings.md) - All endpoints, types, settings

### I want to manage users programmatically
1. [User Management](examples/user-management.md) - CRUD, pagination, bulk ops
2. [Users Reference](references/users.md) - Endpoints, user types, scopes

### I want to download recordings automatically
1. [Recording Pipeline](examples/recording-pipeline.md) - Webhook-triggered downloads
2. [Recordings Reference](references/recordings.md) - File types, download auth

### I want to receive real-time events
1. [Webhook Server](examples/webhook-server.md) - CRC validation, signature check
2. Cross-reference: [zoom-webhooks](../webhooks/SKILL.md) for comprehensive webhook docs
3. Cross-reference: [zoom-websockets](../websockets/SKILL.md) for WebSocket events

### I want to use GraphQL instead of REST
1. [GraphQL Queries](examples/graphql-queries.md) - Queries, mutations, pagination
2. [GraphQL Reference](references/graphql.md) - Available entities, scopes, rate limits

### I want to set up authentication
1. [Authentication Flows](concepts/authentication-flows.md) - All OAuth methods
2. Cross-reference: [zoom-oauth](../oauth/SKILL.md) for full OAuth implementation

### I'm hitting rate limits
1. [Rate Limiting Strategy](concepts/rate-limiting-strategy.md) - Limits by plan, strategies
2. [Rate Limits Reference](references/rate-limits.md) - Detailed tables
3. [Common Issues](troubleshooting/common-issues.md) - Practical solutions

### I'm getting errors
1. [Common Errors](troubleshooting/common-errors.md) - Error code tables
2. [Common Issues](troubleshooting/common-issues.md) - Diagnostic workflow

### I want to build webinars
1. [Webinars Reference](references/webinars.md) - Endpoints, types, registrants
2. [Meeting Lifecycle](examples/meeting-lifecycle.md) - Similar patterns apply

### I want to integrate Zoom Phone
1. [Phone Reference](references/phone.md) - Phone API endpoints
2. [Rate Limiting Strategy](concepts/rate-limiting-strategy.md) - Separate Phone rate limits

---

## Most Critical Documents

### 1. API Architecture (FOUNDATION)
**[concepts/api-architecture.md](concepts/api-architecture.md)**

Essential knowledge before making any API call:
- Base URLs and regional endpoints
- The `me` keyword rules (different per app type!)
- Meeting ID vs UUID double-encoding
- ISO 8601 time formats (UTC vs local)
- Download URL authentication

### 2. Rate Limiting Strategy (MOST COMMON PRODUCTION ISSUE)
**[concepts/rate-limiting-strategy.md](concepts/rate-limiting-strategy.md)**

Rate limits are per-account, shared across all apps:
- Free: 4/sec Light, 2/sec Medium, 1/sec Heavy
- Pro: 30/sec Light, 20/sec Medium, 10/sec Heavy
- Business+: 80/sec Light, 60/sec Medium, 40/sec Heavy
- Per-user: 100 meeting create/update per day

### 3. Meeting Lifecycle (MOST COMMON TASK)
**[examples/meeting-lifecycle.md](examples/meeting-lifecycle.md)**

Complete CRUD with webhook integration — the pattern most developers need first.

---

## Key Learnings

### Critical Discoveries:

1. **JWT app type is deprecated** — use Server-to-Server OAuth
   - The JWT *app type* on Marketplace is deprecated, NOT JWT token signatures
   - See: [Authentication Flows](concepts/authentication-flows.md)

2. **`me` keyword behaves differently by app type**
   - User OAuth: MUST use `me`
   - S2S OAuth: MUST NOT use `me`
   - See: [API Architecture](concepts/api-architecture.md)

3. **Rate limiting is nuanced (don’t assume a single global rule)**
   - Limits can vary by endpoint and may be enforced at account/app/user levels
   - Treat quotas as potentially shared across your account and implement backoff
   - Monitor rate limit response headers (for example `X-RateLimit-Remaining`)
   - See: [Rate Limiting Strategy](concepts/rate-limiting-strategy.md)

4. **100 meeting creates per user per day**
   - This is a hard per-user limit, not related to rate limits
   - Distribute across host users for bulk operations
   - See: [Rate Limiting Strategy](concepts/rate-limiting-strategy.md)

5. **UUID double-encoding is required for certain UUIDs**
   - UUIDs starting with `/` or containing `//` must be double-encoded
   - See: [API Architecture](concepts/api-architecture.md)

6. **Pagination: use `next_page_token`, not `page_number`**
   - `page_number` is legacy and being phased out
   - `next_page_token` is the recommended approach
   - See: [Common Issues](troubleshooting/common-issues.md)

7. **GraphQL is at `/v3/graphql`, not `/v2/`**
   - Single endpoint, cursor-based pagination
   - Rate limits apply per-field (each field = one REST equivalent)
   - See: [GraphQL Queries](examples/graphql-queries.md)

---

## Quick Reference

### "401 Unauthorized"
→ [Authentication Flows](concepts/authentication-flows.md) - Token expired or wrong scopes

### "429 Too Many Requests"
→ [Rate Limiting Strategy](concepts/rate-limiting-strategy.md) - Check headers for reset time

### "Invalid token" when using userId
→ [API Architecture](concepts/api-architecture.md) - User OAuth apps must use `me`

### "How do I paginate results?"
→ [Common Issues](troubleshooting/common-issues.md) - Use `next_page_token`

### "Webhooks not arriving"
→ [Webhook Server](examples/webhook-server.md) - CRC validation required

### "Recording download fails"
→ [Recording Pipeline](examples/recording-pipeline.md) - Bearer auth + follow redirects

### "How do I create a meeting?"
→ [Meeting Lifecycle](examples/meeting-lifecycle.md) - Full working examples

---

## Related Skills

| Skill | Use When |
|-------|----------|
| **[zoom-oauth](../oauth/SKILL.md)** | Implementing OAuth flows, token management |
| **[zoom-webhooks](../webhooks/SKILL.md)** | Deep webhook implementation, event catalog |
| **[zoom-websockets](../websockets/SKILL.md)** | WebSocket event streaming |
| **[zoom-general](../general/SKILL.md)** | Cross-product patterns, community repos |

---

**Based on Zoom REST API v2 (current) and GraphQL v3 (beta)**

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
