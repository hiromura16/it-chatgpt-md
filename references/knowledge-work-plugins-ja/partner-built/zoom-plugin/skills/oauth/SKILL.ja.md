# OAuth認可

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/oauth/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/oauth/SKILL.md`

## 定義情報

- 登録名　`zoom-oauth`
- 用途　Zoom認証のリファレンススキル。アプリの認証、付与の種類、スコープ、トークンリフレッシュ動作、またはZoomOAuthの失敗をデバッグするときに、authワークフローへのルーティング後に使用してください。
- 利用者による呼び出し　`false`
呼び出しの例
  - Zoomオース
  - Zoom認証
  - Zoom権限
  - サーバからサーバーオースへ
  - s2s オース
  - Zoomアクセストークン
  - Zoomリフレッシュトークン
  - 認可コードフロー
  - デバイス認証
  - プッチ
  - zoom API認証
  - oauth エラー 4709
  - oauth エラー 4733
  - oauth エラー 4735
  - uriの不一致をリダイレクト


# Zoom OAuth

Zoomオースとトークンのライフサイクル動作に関する背景参照。優先順位`setup-zoom-oauth`は、このスキルを正確なフロー、スコープ、エラーの詳細に使用します。

# Zoom OAuth

ZoomAPIの認証と認可。

## ⊙ 完全なドキュメント

包括的なガイド、生産パターン、トラブルシューティングについては、**統合インデックスセクション**を参照してください。

クイックナビゲーション:
- [5分ランブック](RUNBOOK.md) - ディープデバッグ前のプリフライトチェック
- [OAuth フロー](concepts/oauth-flows.md) - どの流れが使えるか、それぞれの作品の使い方
- [トークンのライフサイクル](concepts/token-lifecycle.md) - 期待、リフレッシュ、および取消
- [生産事例](examples/s2s-oauth-redis.md) - Redis caching, MySQL ストレージ, 自動リフレッシュ
- [問題への対処](troubleshooting/common-errors.md) - エラーコード4700-4741

## 前提条件

- Zoomアプリ作成 [マーケットプレイス](https://marketplace.zoom.us/)
- クライアントIDとクライアントシークレット
- S2S OAuthの場合:アカウントID

## 4つの認可のユースケース

| ユースケース | アプリの種類 | 助成対象種 | 業界名 |
|----------|----------|------------|---------------|
| **口座認証** | サーバー・ツー・サーバー | `account_credentials` | クライアント認証の付与、M2M、2本目のOAuth |
| **ユーザー認証** | 総合案内 | `authorization_code` | 認証コード グラント、3本目の OAuth |
| **デバイス認証** | 総合案内 | `urn:ietf:params:oauth:grant-type:device_code` | デバイス認証補助金(RFC 8628) |
| **クライアントの認可** | 総合案内 | `client_credentials` | クライアント認証の付与(chatbot-scoped) |

### 業界用語

| 用語集 | 意味する |
|------|---------|
| **二つのレギュラー OAuth** | ユーザが関与しない(クライアント ↔ サーバー) |
| **3 脚 OAuth** | ユーザが関与する(ユーザー ↔ クライアント ⇔ サーバー) |
| **M2M** | マシンツーマシン(バックエンドサービス) |
| **パブリッククライアント** | 秘密(モバイル、スパ)を守らない → PKCE |
| **機密クライアント** | 秘密を保持することができます(バックエンドサーバ) |
| **PKCE** | コード交換(RFC 7636)の証拠キー、発音"pixy" |

### どのフローを使うべきか?

``````text
                              ┌─────────────────────┐
                              │ 新着情報 │
                              │ 建物? │
                              └──────────┬──────────┘
                                         │
                    ┌────────────────────┼────────────────────┐
                    │                    │                    │
                    ▼                    ▼                    ▼
          ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
          │ バックエンド │ │ その他のアプリ │ │ チャットボットのみ │
          │ 自動化 │ │ │ ユーザー/アカウント │ │ │ (Team Chat) │
          │ │ │
          └────────┬────────┘  └────────┬────────┘  └────────┬────────┘
                   │                    │                    │
                   ▼                    │                    ▼
          ┌─────────────────┐           │           ┌─────────────────┐
          │ │ │
          │ (S2S OAuth) │ │ │ │ (チャットボット) │
          └─────────────────┘           │           └─────────────────┘
                                        │
                                        ▼
                              ┌─────────────────────┐
                              │ デバイスは │
                              │ ブラウザ? │
                              └──────────┬──────────┘
                                         │
                         ┌───────────────┴───────────────┐
                         │ ◯ ◯
                         ▼                               ▼
          ┌─────────────────────────┐         ┌─────────────────┐
          │ お客様の声 │ │ │
          │ (Device Flow) │ │ (Auth Code) │
          │                         │         │                 │
          │ │ │
          │ • スマートテレビ │ │ パブリッククライアント │
          │ • SDK のミーティング │ │ │
          └─────────────────────────┘         └─────────────────┘
``````

---

## 認証(サーバー・ツー・サーバー OAuth)

ユーザのやり取りなしでバックエンドの自動化のため。

### アクセストークンをリクエスト

``````text
POST https://zoom.us/oauth/token?grant_type=account_credentials&account_id={ACCOUNT_ID}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

### 応答

``````text
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "user:read:user:admin",
  "api_url": "https://api.zoom.us"
}
``````

### リフレッシュ

アクセストークンが期限切れになった **1時間** . 別のリフレッシュフローなし - 新しいトークンだけを要求します。

---

## ユーザー認証(Authorization Code Flow)

ユーザーの代わりに行動するアプリ

### ステップ1: ユーザをリダイレクトして認証する

``````text
https://zoom.us/oauth/authorize?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}
``````

利用条件 `https://zoom.us/oauth/authorize` 同意する `https://zoom.us/oauth/token` トークン交換用。

**任意変数:**

| パラメータ | 説明 |
|-----------|-------------|
| `state` | CSRF 保護、フローを通じて状態を維持 |
| `code_challenge` | PKCE(以下参照) |
| `code_challenge_method` | `S256` または `plain` (デフォルト: プレーン) |

### ステップ2: ユーザ認証

- ユーザーのサインと許可を付与
- 認証コードで`redirect_uri`にリダイレクトします。
``````text
  https://example.com/?code={AUTHORIZATION_CODE}
``````

### ステップ3:トークンの交換コード

``````text
POST https://zoom.us/oauth/token?grant_type=authorization_code&code={CODE}&redirect_uri={REDIRECT_URI}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

**PKCEを使って:** `code_verifier` パラメータを追加します。

### 応答

``````text
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "refresh_token": "eyJ...",
  "expires_in": 3600,
  "scope": "user:read:user",
  "api_url": "https://api.zoom.us"
}
``````

### トークンをリフレッシュ

``````text
POST https://zoom.us/oauth/token?grant_type=refresh_token&refresh_token={REFRESH_TOKEN}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

- アクセストークンが期限切れになった **1時間**
- トークンの寿命が変化する可能性がある。~90日は、一部のユーザーベースのフローに共通しています。ランタイムエラー+再オースフォールバックを変更し、依存できるコンフィギュレーション/ビューアとして扱います。
- 常に最新のリフレッシュトークンを次のリクエストに使用してください
- リフレッシュトークンが期限切れとなった場合、ユーザを認証URLにリダイレクトしてフローを再起動します。

### ユーザーレベル対アカウントレベルのアプリ

| 種類 | 誰が承認できるか | スコープアクセス |
|------|-------------------|--------------|
| **ユーザーレベルの** | 個々のユーザー | 自分自身にスコープ |
| **口座レベルの** | 管理者権限を持つユーザー | 口座全体アクセス(管理者スコープ) |

---

## デバイス認証(デバイスフロー)

ブラウザのないデバイス(例:SDKのミーティングアプリ)

### 前提条件

機能 > 埋め込み式 > ミーティングSDKを有効にする

### ステップ1: デバイスコードをリクエストする

``````text
POST https://zoom.us/oauth/devicecode?client_id={CLIENT_ID}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

### 応答

``````text
{
  "device_code": "DEVICE_CODE",
  "user_code": "abcd1234",
  "verification_uri": "https://zoom.us/oauth_device",
  "verification_uri_complete": "https://zoom.us/oauth/device/complete/{CODE}",
  "expires_in": 900,
  "interval": 5
}
``````

### ステップ2:ユーザー認証

直接ユーザーへ:
- `verification_uri` マニュアルエントリの `user_code` を表示
- `verification_uri_complete` (ユーザコードは事前に入力)

ユーザーのサインをし、アプリを有効化します。

### ステップ3:トークンの投票

ユーザが許可するまで`interval`(5秒)に投票します。

``````text
POST https://zoom.us/oauth/token?grant_type=urn:ietf:params:oauth:grant-type:device_code&device_code={DEVICE_CODE}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

### 応答

``````text
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "refresh_token": "eyJ...",
  "expires_in": 3599,
  "scope": "user:read:user user:read:token",
  "api_url": "https://api.zoom.us"
}
``````

### ポーリング対応

| 応答 | 意味する | 対応 |
|----------|---------|--------|
| トークンが返された | ユーザ権限 | トークンを保存し、完了 |
| `error: authorization_pending` | ユーザは未承認 | 間隔でポーリングを保って下さい |
| `error: slow_down` | ポーリングがあまりにも高速 | 5秒で間隔を増加させる |
| `error: expired_token` | デバイスコードが無効化(15分) | ステップ1からフローを再起動する |
| `error: access_denied` | ユーザは承認を拒否しました | ハンドルのdenialは、再試しません |

### ポーリングの実装

``````text
async function pollForToken(deviceCode, interval) {
  while (true) {
    await sleep(interval * 1000);
    
    try {
      const response = await axios.post(
        `https://zoom.us/oauth/token?grant_type=urn:ietf:params:oauth:grant-type:device_code&device_code=${deviceCode}`,
        null,
        { headers: { 'Authorization': `Basic ${credentials}` } }
      );
      return response.data; // 成功 - トークンを獲得
    } catch (error) {
      const err = error.response?.data?.error;
      if (err === 'authorization_pending') continue;
      if (err === 'slow_down') { interval += 5; continue; }
      throw error; // expired_token または access_denied
    }
  }
}
``````

### リフレッシュ

ユーザー認証と同じです。リフレッシュトークンが期限切れになると、デバイスをステップ1からフローを再起動します。

---

## クライアント認証(チャットボット)

チャットボットメッセージ操作のみ。

### トークンをリクエストする

``````text
POST https://zoom.us/oauth/token?grant_type=client_credentials

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

### 応答

``````text
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "imchat:bot",
  "api_url": "https://api.zoom.us"
}
``````

### リフレッシュ

トークンが期限切れになった **1時間** . リフレッシュフローなし - 新しいトークンだけをリクエストします。

---

## アクセストークンの使用

### コールAPI

``````text
GET https://api.zoom.us/v2/users/me

Headers:
Authorization: Bearer {ACCESS_TOKEN}
``````

### テキスト

交換する `userID` とりあえず `me` トークンの関連ユーザーをターゲットにするには:

| エンドポイント | メソッド |
|----------|---------|
| `/v2/users/me` | GET, パッチ |
| `/v2/users/me/token` | GET |
| `/v2/users/me/meetings` | GET, ポスト |

---

## アクセストークンの回収

あらゆる認可タイプに対応

``````text
POST https://zoom.us/oauth/revoke?token={ACCESS_TOKEN}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

### 応答

``````text
{
  "status": "success"
}
``````

---

## PKCE(コード交換用プロファイトキー)

秘密(モバイルアプリ、SPA、デスクトップアプリ)を安全に保存できないパブリッククライアント向け。

### PKCE を使用するとき

| クライアントタイプ | PKCE を使う? | おすすめの理由 |
|-------------|-----------|-----|
| モバイルアプリ | **はい** | クライアントの秘密を安全に保存することはできません |
| シングルページアプリ(SPA) | **はい** | JavaScript はユーザが閲覧する |
| デスクトップアプリ | **はい** | バイナリは分解することができます |
| 会議SDK(クライアント側) | **はい** | ユーザーのデバイス上で実行 |
| バックエンドサーバ | 任意 | 秘密を保持できますが、PKCEはセキュリティを追加します |

### PKCE の仕組み

``````text
┌──────────┐                              ┌──────────┐                    ┌──────────┐
│ クライアント │ │ Zoom │ │ Zoom │
│ アプリ │ │ Auth │ │ │ トークン │
└────┬─────┘                              └────┬─────┘                    └────┬─────┘
     │                                         │                              │
     │ 1. 生成する code_verifier (ランダム) │ │
     │ 2. 作成する code_challenge = SHA256(バウチャー) │
     │                                         │                              │
     │ ──────── ─ 作者+ code_challenge ──► │ │
     │                                         │                              │
     │ ◄────── authorization_code ──────────── │                              │
     │                                         │                              │
     │ ───── code_verifier ─┼────────────────────────────► │
     │                                         │                              │
     │ │ 確認:SHA256(バウチャー) │
     │ │ ==チャレンジ │
     │                                         │                              │
     │ ◄───────────────────────────────────────┼─────── access_token ──────── │
     │                                         │                              │
``````

### 実装(Node.js)

``````text
const crypto = require('crypto');

function generatePKCE() {
  const verifier = crypto.randomBytes(32).toString('base64url');
  const challenge = crypto.createHash('sha256').update(verifier).digest('base64url');
  return { verifier, challenge };
}

const pkce = generatePKCE();

const authUrl = `https://zoom.us/oauth/authorize?` +
  `response_type=code&` +
  `client_id=${CLIENT_ID}&` +
  `redirect_uri=${REDIRECT_URI}&` +
  `code_challenge=${pkce.challenge}&` +
  `code_challenge_method=S256`;

// コールバックのセッションでpkce.verifierを保存
``````

### PKCE とのトークン交換

``````text
POST https://zoom.us/oauth/token?grant_type=authorization_code&code={CODE}&redirect_uri={REDIRECT_URI}&code_verifier={VERIFIER}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
``````

---

## 不正利用

ユーザーがアプリを削除した場合、Zoomは、認証通知エンドポイントURLにWebhookを送信します。

### Webhookイベント

``````text
{
  "event": "app_deauthorized",
  "event_ts": 1740439732278,
  "payload": {
    "account_id": "ACCOUNT_ID",
    "user_id": "USER_ID",
    "signature": "SIGNATURE",
    "deauthorization_time": "2019-06-17T13:52:28.632Z",
    "client_id": "CLIENT_ID"
  }
}
``````

### 条件:

- **関連するすべてのユーザーデータを削除する** 開催終了後
- **webhook の署名を検証する**(秘密トークン、検証トークンは10月20日を廃止)
- パブリックアプリのみが不正なWebhookを受け取る(プライベート/開発者アプリではなく)

---

## 事前承認フロー

一部のZoomアカウントでは、ユーザーがアプリを承認できるようにする前に、マーケットプレイス管理者が事前承認が必要です。

- ユーザーは、管理者から事前のリクエストを承認できます
- 口座レベルのアプリ(管理者スコープ)は、適切な権限を要求します

---

## アクティブアプリのノディファイア (AAN)

ミーティング機能では、コンテンツへのアクセスをリアルタイムでリアルタイムに行うアプリを表示します。

- アイコン+ツールチップをアプリ情報、アクセスされているコンテンツタイプ、アカウント承認
- 対応:Zoomクライアント 5.6.7+、会議SDK 5.9.0+

---

## OAuthの権限範囲

### スコープタイプ

| 種類 | 説明 | のために |
|------|-------------|-----|
| **クラシックスコープ** | 脚本スコープ(ユーザー、管理者、マスターレベル) | 既存のアプリ |
| **粒状スコープ** | 任意サポートの新しく微結晶された規模 | 新規アプリ |

### 従来のスコープ

以前に作成したアプリの場合。3つのレベル:
- **ユーザーレベルの** : 個々のユーザーのデータへのアクセス
- **管理者レベル** : 口座全体アクセス、管理者権限が必要です
- **マスターレベル** : マスターサブアカウントのセットアップには、アカウントオーナーが必要です

完全なリスト: https://developers.zoom.us/docs/integrations/oauth-scopes/

### 詳細スコープ

新規アプリの場合: フォーマット: `&lt;service>:&lt;action>:&lt;data_claim>:&lt;access>`

| コンポーネント | バリュー |
|-----------|--------|
| **業務内容** | `meeting` , `webinar` , `user` , `recording` , 等 |
| **アクション** | `read`, `write`, `update`, `delete` |
| **data_claim** | データカテゴリ(例: `participants` , `settings` ) |
| **アクセス** | 空 (ユーザ), `admin` , `master` |

事例: `meeting:read:list_meetings:admin`

完全なリスト: https://developers.zoom.us/docs/integrations/oauth-scopes-granular/

### オプションのスコープ

粒状スコープは、 **任意** - ユーザーがそれらに付与するかどうかを選択します。

**基本認証** (ビルドフローのデフォルト値を使用します):
``````text
https://zoom.us/oauth/authorize?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}
``````

**高度な承認**(要求ごとの注文の規模):
``````text
https://zoom.us/oauth/authorize?client_id={CLIENT_ID}&response_type=code&redirect_uri={REDIRECT_URI}&scope={required_scopes}&optional_scope={optional_scopes}
``````

**以前に付与されたスコープを含める:**
``````text
https://zoom.us/oauth/authorize?...&include_granted_scopes&scope={additional_scopes}
``````

### クラシックをグラニューラへ移行

1. 管理 > アプリを選択 > 編集
2. スコープページ > 開発タブ > **プロフィール** をクリックします。
3. 自動割り当てられた粒状スコープを見直し、不必要な削除、オプションマーク
4. 試験結果
5. 生産タブ > クリック **プロフィール**

**注記**
- スコープの移行や縮小のみで必要なレビューはありません
- 既存のユーザートークンは、再承認まで、古典的なスコープ値で継続します
- 移行後に新しいユーザーが粒度スコープを取得

---

## 一般的なエラーコード

| コード | 新着情報 | 解決方法 |
|------|---------|----------|
| 4700 | トークンは空にすることはできません | 認証ヘッダーに有効なトークンがないかチェック |
| 4702/4704 | 無効なクライアント | クライアント ID とクライアントシークレットの検証 |
| 4705 | 助成対象外の種類 | 用途: `account_credentials` , `authorization_code` , `urn:ietf:params:oauth:grant-type:device_code` , または `client_credentials` |
| 4706 | クライアントIDまたは秘密の欠落 | ヘッダーまたはリクエストのパラメータに認証情報を追加 |
| 4709 | URIの誤差をリダイレクトする | redirect_uri マッチアプリの設定を正確に確認(スラッシュの追跡を含む) |
| 4711 | トークンを無効に更新 | トークンスコープはクライアントスコープに一致しません |
| 4717 | アプリが無効になっています | Zoomサポートに連絡する |
| 4733 | コードが期限切れになります | 認証コードが5分に期限切れ - フローを再起動 |
| 4734 | 無効な認証コード | 認証コードの再生 |
| 4735 | トークンの所有者は存在しません | ユーザはアカウントから削除されました - 再承認 |
| 4741 | トークンが再発されました | 最新の認証から最新のトークンを使用する |

完全なエラーリストについては、 `references/oauth-errors.md` を参照してください。

---

## 早見表

| フローリング | 助成対象種 | トークン有効期限 | リフレッシュ |
|------|------------|--------------|---------|
| 口座(S2S) | `account_credentials` | 1時間 | 新規トークンをリクエストする |
| ユーザー | `authorization_code` | 1時間 | 利用する refresh_token (90日間) |
| デバイス | `urn:ietf:params:oauth:grant-type:device_code` | 1時間 | 利用する refresh_token (90日間) |
| クライアント(チャットボット) | `client_credentials` | 1時間 | 新規トークンをリクエストする |

---

## デモガイド

OAuth デモアプリをビルドすると、そのデモプロジェクトで実行中の URL をドキュメント化します。
README または `.env.example` は、この共有スキルでは使用できません。

## 参考資料

- **OAuth ドキュメント**: https://developers.zoom.us/docs/integrations/oauth/
- **S2S OAuth ドキュメント**: https://developers.zoom.us/docs/internal-apps/s2s-oauth/
- **PKCEブログ**: https://developers.zoom.us/blog/pcke-oauth-with-postman-rest-api/
- **クラシックスコープ**: https://developers.zoom.us/docs/integrations/oauth-scopes/
- **粒状スコープ**: https://developers.zoom.us/docs/integrations/oauth-scopes-granular/

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

## クイックスタートパス

**OAuth をZoomする新しい場合は、次の注文に従ってください。**

1. **プレッションライトチェックを最初に実行する** → [RUNBOOK.md](RUNBOOK.md)

2. **OAuth フローを選択** → [concepts/oauth-flows.md](concepts/oauth-flows.md)
   - 4つの流れ:S2S (バックエンド)、ユーザー(SaaS)、デバイス(ブラウザーなし)、チャットボット
   - 決定行列:どのフローがユースケースに収まるか?

3. **トークンのライフサイクルを把握** → [concepts/token-lifecycle.md](concepts/token-lifecycle.md)
   - **CRITICAL** :トークンの有効期限、更新、およびリムーク解除方法
   - 共通落とし穴:リフレッシュトークンの回転

4. **フローを実装** → ジャンプ例:
   - バックエンドの自動化 → [examples/s2s-oauth-redis.md](examples/s2s-oauth-redis.md)
   - SaaSアプリ → [examples/user-oauth-mysql.md](examples/user-oauth-mysql.md)
   - モバイル/SPA → [examples/pkce-implementation.md](examples/pkce-implementation.md)
   - デバイス(テレビ/キオスク) → [examples/device-flow.md](examples/device-flow.md)

5. **Fix URIの問題のリダイレクト** → [troubleshooting/redirect-uri-issues.md](troubleshooting/redirect-uri-issues.md)
   - 最も一般的な OAuth エラー: URI の誤ったマッチをリダイレクトする

6. **トークンのリフレッシュを実装** → [examples/token-refresh.md](examples/token-refresh.md)
   - 自動ミドルウェアパターン
   - ハンドルのリフレッシュトークンの回転

7. **エラーのトラブルシューティング** → [troubleshooting/common-errors.md](troubleshooting/common-errors.md)
   - エラーコード表(4700-4741範囲)
   - 迅速な診断ワークフロー

---

## ドキュメント構造

``````text
oauth/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
│
├──コンセプト/ #コアOAuthのコンセプト
│ ├── oauth-flows.md # 4 流れ: S2S, User, Device, Chatbot
│ ├── トークン・ライフサイクル・マインド # 体験、リフレッシュ、リボカレーション
│ ├── pkce.md # PKCE 公客向けセキュリティ
│ ├──スコープ-アーキテクチュア.md # クラシック対粒
│ └── ステートパラメータ # CSRF 状態保護
│
├──例/ # 完全な作業コード
│ ├── s2s-oauth-basic.md # S2S OAuth 最小限の例
│ ├── s2s-oauth-redis.md # S2S OAuth with Redis caching (制作)
│ ├── ユーザー・オース・バシカルのmd # ユーザー・オーズ最小限の例
│ ├── user-oauth-mysql.md # MySQL + 暗号化でユーザ OAuth を操作する (制作)
│ ├── デバイスフロー # デバイス認証フロー
│ ├── pkce-implementation.md # PKCE for SPAs/mobile アプリ
│ └── トークン・レフレッシュ・Md # 自動レフレーシャミドルウェアパターン
│
├──トラブルシューティング/ #問題解決ガイド
│ ├── 共通エラー # エラーコード 4700-4741
│ ├── リダイレクト・リッスイシュー.md # 最も一般的な OAuth エラー
│ ├──トークン・イシュー.md # 期限切れ、再発、無効なトークン
│ └──スコープ・issues.md # スコープの誤差のエラー
│
└──参考文献/ # リファレンスドキュメント
    ├── oauth-errors.md # 完全なエラーコード参照
    ├── クラシックスコープのリファレンス
    └── 粒状スコープ.md # 粒状スコープ参照
``````

---

## 使用事例

### 自分のアカウントでZoomタスクを自動化したい
1. [OAuth フロー](concepts/oauth-flows.md) - S2S OAuth 説明
2. [S2S OAuth のレディス](examples/s2s-oauth-redis.md) - レッドキャッシングによる生産パターン
3. [トークンのライフサイクル](concepts/token-lifecycle.md) - 1hrトークン、リフレッシュなし

### 他のZoomユーザー向けにSaaSアプリを作成したい
1. [OAuth フロー](concepts/oauth-flows.md) - ユーザー OAuth 説明
2. [ユーザー OAuth MySQL](examples/user-oauth-mysql.md) - 暗号化による制作パターン
3. [トークンがリフレッシュ](examples/token-refresh.md) - 自動更新ミドルウェア
4. [URI のリダイレクトの問題](troubleshooting/redirect-uri-issues.md) - 最も一般的なエラーを修正

### モバイルやSPAアプリをビルドしたい
1. [PKCE](concepts/pkce.md) - 公共のクライアントにPKCEが必要な理由
2. [PKCE 実装](examples/pkce-implementation.md) - 完全なコード例
3. [状態変数](concepts/state-parameter.md) - CSRF 保護

### ブラウザなしでデバイス用のアプリを作成したい(テレビ、キオスク)
1. [OAuth フロー](concepts/oauth-flows.md) - デバイスの流れの説明
2. [デバイスフロー例](examples/device-flow.md) - 完全ポーリング実装
3. [よくあるエラー](troubleshooting/common-errors.md) - デバイス固有のエラー

### チームチャットボットの構築
1. [OAuth フロー](concepts/oauth-flows.md) - チャットボットの流れの説明
2. [S2S OAuth 基本](examples/s2s-oauth-basic.md) - 類似パターン、異なる付与タイプ
3. [スコープアーキテクチャ](concepts/scopes-architecture.md) - Chatbot 固有のスコープ

### URIエラーをリダイレクトするようになりました (4709)
1. [URI のリダイレクトの問題](troubleshooting/redirect-uri-issues.md) - **詳しくはこちら**
2. [よくあるエラー](troubleshooting/common-errors.md) - エラーの詳細
3. [ユーザー OAuth 基本](examples/user-oauth-basic.md) - 正しいパターンを見る

### トークンエラー(4700-4741)を取得しています
1. [トークンの問題](troubleshooting/token-issues.md) - 診断ワークフロー
2. [トークンのライフサイクル](concepts/token-lifecycle.md) - 満了の把握
3. [トークンがリフレッシュ](examples/token-refresh.md) - 自動リフレッシュを実施
4. [よくあるエラー](troubleshooting/common-errors.md) - エラーコード表

### スコープエラーが出ている (4711)
1. [スコープの問題](troubleshooting/scope-issues.md) - ミズマッチの原因
2. [スコープアーキテクチャ](concepts/scopes-architecture.md) - クラシック対粒
3. [従来のスコープ](references/classic-scopes.md) - スコープの完全参照
4. [詳細スコープ](references/granular-scopes.md) - 粒度スコープ参照

### トークンをリフレッシュする必要があります
1. [トークンのライフサイクル](concepts/token-lifecycle.md) - リフレッシュするとき
2. [トークンがリフレッシュ](examples/token-refresh.md) - ミドルウェアパターン
3. [トークンの問題](troubleshooting/token-issues.md) - 一般的な間違い

### クラシックと粒状スコープの違いを理解したい
1. [スコープアーキテクチャ](concepts/scopes-architecture.md) - **完全な比較**
2. [従来のスコープ](references/classic-scopes.md) - `resource:level` フォーマット
3. [詳細スコープ](references/granular-scopes.md) - `service:action:data_claim:access` フォーマット

### OAuth の実装を安全にする必要がある
1. [PKCE](concepts/pkce.md) - 公共のクライアントのセキュリティ
2. [状態変数](concepts/state-parameter.md) - CSRF 保護
3. [ユーザー OAuth MySQL](examples/user-oauth-mysql.md) - 残りの部分でトークン暗号化

### JWTアプリからS2S OAuthに移行したい
1. [S2S OAuth のレディス](examples/s2s-oauth-redis.md) - 近代的な置換
2. [トークンのライフサイクル](concepts/token-lifecycle.md) - 異なるトークンの動作

> **注意:** : JWT App Type は、サーバー・ツー・サーバ・オートメーションの S2S OAuth に移行しました。

---

## 重要な文書

### 1. OAuth フロー(決定書)
[concepts/oauth-flows.md](concepts/oauth-flows.md)

4 の流れのどの部分が使用するかを理解して下さい:
- **S2S OAuthの特長** : バックエンドの自動化(アカウント)
- **ユーザー OAuth** : SaaSアプリ(ユーザが承認する)
- **デバイスフロー** : ブラウザのないデバイス
- **チャットボット** : チームチャットボットのみ

### 2. トークンライフサイクル(MOSTコモンズ)
[concepts/token-lifecycle.md](concepts/token-lifecycle.md)

OAuth の問題の99%は誤解から成ります:
- トークンの有効期限(1時間毎に)
- トークンの回転をリフレッシュ(新しいリフレッシュトークンを保存しない)
- 取消行動(トークンを全て無効化)

### 3. 再方向のURIの問題(MOSTコンモンエラー)
[troubleshooting/redirect-uri-issues.md](troubleshooting/redirect-uri-issues.md)

エラー4709("リダイレクトURIの不一致")は、#1 OAuthエラーです。
必然的にマッチする(スラッシュ、http対httpsを含む)。

---

## 主要学習

### 重要な発見:

1. **トークンの回転を新たにして下さい**
   - リフレッシュトークンは、新しいリフレッシュトークンを返します。
   - 古いリフレッシュトークンが無効になります
   - 新しいトークンを保存できなかったら、4735エラーが発生します
   - 参照: [トークンがリフレッシュ](examples/token-refresh.md)

2. **S2S OAuth は、Redis を使用する, ユーザー OAuth データベースを使用する**
   - S2S:アカウント全体でシングルトークン → レジス(エピヘムアル)
   - ユーザー: ユーザトークン → データベース (永続)
   - 参照: [S2S OAuth のレディス](examples/s2s-oauth-redis.md) 対 [ユーザー OAuth MySQL](examples/user-oauth-mysql.md)

3. **再ダイレクトURIは、EXACTLYにマッチする必要があります**
   - トレイルリングスラッシュ問題: `/callback`  `/callback/`
   - プロトコルの問題: `http://`  `https://`
   - 港の問題: `:3000`  `:3001`
   - 参照: [URI のリダイレクトの問題](troubleshooting/redirect-uri-issues.md)

4. **パブリッククライアントのPKCE必須**
   - モバイルアプリ CANNOT は秘密を保持します
   - SPAS CANNOTは秘密を保持します
   - PKCE は、認可コードのインターセプションを防止します。
   - 参照: [PKCE](concepts/pkce.md)

5. **状態変数はCSRFを防いで下さい**
   - リダイレクト前のランダムな状態を生成
   - セッションで保存
   - コールバックで確認する
   - 参照: [状態変数](concepts/state-parameter.md)

6. **トークンストレージは暗号化される必要があります**
   - プレーンテキストにトークンを格納する
   - AES-256 最小限の使用
   - 参照: [ユーザー OAuth MySQL](examples/user-oauth-mysql.md)

7. **JWTアプリタイプが廃止(2023)年6月**
   - 新規JWTアプリを作成できません
   - 既存のアプリはまだ機能しますが、最終的には日没になります
   - S2S OAuth または ユーザー OAuth への移行

8. **スコープレベルは承認要件を決定する**
   - 接尾辞無し(ユーザーレベル): 任意のユーザーは、許可することができます
   - `:admin` : 管理者権限が必要
   - `:master` : 口座所有者(複数アカウント)が必要です
   - 参照: [スコープアーキテクチャ](concepts/scopes-architecture.md)

9. **認可コード 5分で終了**
   - トークンの交換コードは、すぐに
   - 認可コードをキャッシュしないでください
   - 参照: [トークンのライフサイクル](concepts/token-lifecycle.md)

10. **装置の流れは汚染を要求します**
    - 間隔で返される`/devicecode`(通常5秒)
    - ハンドル `authorization_pending` , `slow_down` , `expired_token`
    - 参照: [デバイスフロー](examples/device-flow.md)

---

## 早見表

### 「OAuth フローが使っているのは?」
→ [OAuth フロー](concepts/oauth-flows.md)

### 「リダイレクトURIの不一致エラー(4709)」
→ [URI のリダイレクトの問題](troubleshooting/redirect-uri-issues.md)

### 「トークンが期限切れまたは無効」
→ [トークンの問題](troubleshooting/token-issues.md)

### 「トークン無効 (4735) をリフレッシュ」
→ [トークンがリフレッシュ](examples/token-refresh.md) - 新しいリフレッシュトークンを保存する必要があります

### 「スコープの不一致エラー (4711)」
→ [スコープの問題](troubleshooting/scope-issues.md)

### 「OAuthアプリを安全にする方法」
→ [PKCE](concepts/pkce.md) + [状態変数](concepts/state-parameter.md)

### 「自動リフレッシュを実装するにはどうすればよいですか?
→ [トークンがリフレッシュ](examples/token-refresh.md)

### 「クラシックと粒状スコープの違いは何ですか?」
→ [スコープアーキテクチャ](concepts/scopes-architecture.md)

### 「エラーコードとは何か」
→ [よくあるエラー](troubleshooting/common-errors.md)

---

## ドキュメントバージョン

に基づく **OAuth API v2 のZoom** (2024+)

**推奨される:** JWTアプリタイプ (2023)

---

**ハッピーコーディング!**

覚えておいてください。 [OAuth フロー](concepts/oauth-flows.md) で開始して、どのフローがユースケースに収まるかを理解しましょう!

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-oauth
description: Reference skill for Zoom authentication. Use after routing to an auth workflow when choosing app credentials, grant types, scopes, token refresh behavior, or debugging Zoom OAuth failures.
user-invocable: false
triggers:
  - zoom oauth
  - zoom authentication
  - zoom authorization
  - server to server oauth
  - s2s oauth
  - zoom access token
  - zoom refresh token
  - authorization code flow
  - device authorization
  - pkce
  - zoom api authentication
  - oauth error 4709
  - oauth error 4733
  - oauth error 4735
  - redirect uri mismatch
---

# Zoom OAuth

Background reference for Zoom auth and token lifecycle behavior. Prefer `setup-zoom-oauth` first, then use this skill for the exact flow, scope, and error details.

# Zoom OAuth

Authentication and authorization for Zoom APIs.

## 📖 Complete Documentation

For comprehensive guides, production patterns, and troubleshooting, see **Integrated Index section below**.

Quick navigation:
- **[5-Minute Runbook](RUNBOOK.md)** - Preflight checks before deep debugging
- **[OAuth Flows](concepts/oauth-flows.md)** - Which flow to use and how each works
- **[Token Lifecycle](concepts/token-lifecycle.md)** - Expiration, refresh, and revocation
- **[Production Examples](examples/s2s-oauth-redis.md)** - Redis caching, MySQL storage, auto-refresh
- **[Troubleshooting](troubleshooting/common-errors.md)** - Error codes 4700-4741

## Prerequisites

- Zoom app created in [Marketplace](https://marketplace.zoom.us/)
- Client ID and Client Secret
- For S2S OAuth: Account ID

## Four Authorization Use Cases

| Use Case | App Type | Grant Type | Industry Name |
|----------|----------|------------|---------------|
| **Account Authorization** | Server-to-Server | `account_credentials` | Client Credentials Grant, M2M, Two-legged OAuth |
| **User Authorization** | General | `authorization_code` | Authorization Code Grant, Three-legged OAuth |
| **Device Authorization** | General | `urn:ietf:params:oauth:grant-type:device_code` | Device Authorization Grant (RFC 8628) |
| **Client Authorization** | General | `client_credentials` | Client Credentials Grant (chatbot-scoped) |

### Industry Terminology

| Term | Meaning |
|------|---------|
| **Two-legged OAuth** | No user involved (client ↔ server) |
| **Three-legged OAuth** | User involved (user ↔ client ↔ server) |
| **M2M** | Machine-to-Machine (backend services) |
| **Public client** | Can't keep secrets (mobile, SPA) → use PKCE |
| **Confidential client** | Can keep secrets (backend servers) |
| **PKCE** | Proof Key for Code Exchange (RFC 7636), pronounced "pixy" |

### Which Flow Should I Use?

```
                              ┌─────────────────────┐
                              │  What are you       │
                              │  building?          │
                              └──────────┬──────────┘
                                         │
                    ┌────────────────────┼────────────────────┐
                    │                    │                    │
                    ▼                    ▼                    ▼
          ┌─────────────────┐  ┌─────────────────┐  ┌─────────────────┐
          │  Backend        │  │  App for other  │  │  Chatbot only   │
          │  automation     │  │  users/accounts │  │  (Team Chat)    │
          │  (your account) │  │                 │  │                 │
          └────────┬────────┘  └────────┬────────┘  └────────┬────────┘
                   │                    │                    │
                   ▼                    │                    ▼
          ┌─────────────────┐           │           ┌─────────────────┐
          │    ACCOUNT      │           │           │     CLIENT      │
          │   (S2S OAuth)   │           │           │   (Chatbot)     │
          └─────────────────┘           │           └─────────────────┘
                                        │
                                        ▼
                              ┌─────────────────────┐
                              │  Does device have   │
                              │  a browser?         │
                              └──────────┬──────────┘
                                         │
                         ┌───────────────┴───────────────┐
                         │ NO                         YES│
                         ▼                               ▼
          ┌─────────────────────────┐         ┌─────────────────┐
          │        DEVICE           │         │      USER       │
          │     (Device Flow)       │         │  (Auth Code)    │
          │                         │         │                 │
          │ Examples:               │         │ + PKCE if       │
          │ • Smart TV              │         │   public client │
          │ • Meeting SDK device    │         │                 │
          └─────────────────────────┘         └─────────────────┘
```

---

## Account Authorization (Server-to-Server OAuth)

For backend automation without user interaction.

### Request Access Token

```bash
POST https://zoom.us/oauth/token?grant_type=account_credentials&account_id={ACCOUNT_ID}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

### Response

```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "user:read:user:admin",
  "api_url": "https://api.zoom.us"
}
```

### Refresh

Access tokens expire after **1 hour**. No separate refresh flow - just request a new token.

---

## User Authorization (Authorization Code Flow)

For apps that act on behalf of users.

### Step 1: Redirect User to Authorize

```
https://zoom.us/oauth/authorize?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}
```

Use `https://zoom.us/oauth/authorize` for consent, but `https://zoom.us/oauth/token` for token exchange.

**Optional Parameters:**

| Parameter | Description |
|-----------|-------------|
| `state` | CSRF protection, maintains state through flow |
| `code_challenge` | For PKCE (see below) |
| `code_challenge_method` | `S256` or `plain` (default: plain) |

### Step 2: User Authorizes

- User signs in and grants permission
- Redirects to `redirect_uri` with authorization code:
  ```
  https://example.com/?code={AUTHORIZATION_CODE}
  ```

### Step 3: Exchange Code for Token

```bash
POST https://zoom.us/oauth/token?grant_type=authorization_code&code={CODE}&redirect_uri={REDIRECT_URI}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

**With PKCE:** Add `code_verifier` parameter.

### Response

```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "refresh_token": "eyJ...",
  "expires_in": 3600,
  "scope": "user:read:user",
  "api_url": "https://api.zoom.us"
}
```

### Refresh Token

```bash
POST https://zoom.us/oauth/token?grant_type=refresh_token&refresh_token={REFRESH_TOKEN}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

- Access tokens expire after **1 hour**
- Refresh token lifetime can vary; ~90 days is common for some user-based flows. Treat it as configuration/behavior that can change and rely on runtime errors + re-auth fallback.
- Always use the latest refresh token for the next request
- If refresh token expires, redirect user to authorization URL to restart flow

### User-Level vs Account-Level Apps

| Type | Who Can Authorize | Scope Access |
|------|-------------------|--------------|
| **User-level** | Any individual user | Scoped to themselves |
| **Account-level** | User with admin permissions | Account-wide access (admin scopes) |

---

## Device Authorization (Device Flow)

For devices without browsers (e.g., Meeting SDK apps).

### Prerequisites

Enable "Use App on Device" in: Features > Embed > Enable Meeting SDK

### Step 1: Request Device Code

```bash
POST https://zoom.us/oauth/devicecode?client_id={CLIENT_ID}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

### Response

```json
{
  "device_code": "DEVICE_CODE",
  "user_code": "abcd1234",
  "verification_uri": "https://zoom.us/oauth_device",
  "verification_uri_complete": "https://zoom.us/oauth/device/complete/{CODE}",
  "expires_in": 900,
  "interval": 5
}
```

### Step 2: User Authorization

Direct user to:
- `verification_uri` and display `user_code` for manual entry, OR
- `verification_uri_complete` (user code prefilled)

User signs in and allows the app.

### Step 3: Poll for Token

Poll at the `interval` (5 seconds) until user authorizes:

```bash
POST https://zoom.us/oauth/token?grant_type=urn:ietf:params:oauth:grant-type:device_code&device_code={DEVICE_CODE}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

### Response

```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "refresh_token": "eyJ...",
  "expires_in": 3599,
  "scope": "user:read:user user:read:token",
  "api_url": "https://api.zoom.us"
}
```

### Polling Responses

| Response | Meaning | Action |
|----------|---------|--------|
| Token returned | User authorized | Store tokens, done |
| `error: authorization_pending` | User hasn't authorized yet | Keep polling at interval |
| `error: slow_down` | Polling too fast | Increase interval by 5 seconds |
| `error: expired_token` | Device code expired (15 min) | Restart flow from Step 1 |
| `error: access_denied` | User denied authorization | Handle denial, don't retry |

### Polling Implementation

```javascript
async function pollForToken(deviceCode, interval) {
  while (true) {
    await sleep(interval * 1000);
    
    try {
      const response = await axios.post(
        `https://zoom.us/oauth/token?grant_type=urn:ietf:params:oauth:grant-type:device_code&device_code=${deviceCode}`,
        null,
        { headers: { 'Authorization': `Basic ${credentials}` } }
      );
      return response.data; // Success - got tokens
    } catch (error) {
      const err = error.response?.data?.error;
      if (err === 'authorization_pending') continue;
      if (err === 'slow_down') { interval += 5; continue; }
      throw error; // expired_token or access_denied
    }
  }
}
```

### Refresh

Same as User Authorization. If refresh token expires, restart device flow from Step 1.

---

## Client Authorization (Chatbot)

For chatbot message operations only.

### Request Token

```bash
POST https://zoom.us/oauth/token?grant_type=client_credentials

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

### Response

```json
{
  "access_token": "eyJ...",
  "token_type": "bearer",
  "expires_in": 3600,
  "scope": "imchat:bot",
  "api_url": "https://api.zoom.us"
}
```

### Refresh

Tokens expire after **1 hour**. No refresh flow - just request a new token.

---

## Using Access Tokens

### Call API

```bash
GET https://api.zoom.us/v2/users/me

Headers:
Authorization: Bearer {ACCESS_TOKEN}
```

### Me Context

Replace `userID` with `me` to target the token's associated user:

| Endpoint | Methods |
|----------|---------|
| `/v2/users/me` | GET, PATCH |
| `/v2/users/me/token` | GET |
| `/v2/users/me/meetings` | GET, POST |

---

## Revoke Access Token

Works for all authorization types.

```bash
POST https://zoom.us/oauth/revoke?token={ACCESS_TOKEN}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

### Response

```json
{
  "status": "success"
}
```

---

## PKCE (Proof Key for Code Exchange)

For public clients that can't securely store secrets (mobile apps, SPAs, desktop apps).

### When to Use PKCE

| Client Type | Use PKCE? | Why |
|-------------|-----------|-----|
| Mobile app | **Yes** | Can't securely store client secret |
| Single Page App (SPA) | **Yes** | JavaScript is visible to users |
| Desktop app | **Yes** | Binary can be decompiled |
| Meeting SDK (client-side) | **Yes** | Runs on user's device |
| Backend server | Optional | Can keep secrets, but PKCE adds security |

### How PKCE Works

```
┌──────────┐                              ┌──────────┐                    ┌──────────┐
│  Client  │                              │   Zoom   │                    │   Zoom   │
│   App    │                              │  Auth    │                    │  Token   │
└────┬─────┘                              └────┬─────┘                    └────┬─────┘
     │                                         │                              │
     │ 1. Generate code_verifier (random)      │                              │
     │ 2. Create code_challenge = SHA256(verifier)                            │
     │                                         │                              │
     │ ─────── /authorize + code_challenge ──► │                              │
     │                                         │                              │
     │ ◄────── authorization_code ──────────── │                              │
     │                                         │                              │
     │ ─────────────── /token + code_verifier ─┼────────────────────────────► │
     │                                         │                              │
     │                                         │     Verify: SHA256(verifier) │
     │                                         │            == challenge      │
     │                                         │                              │
     │ ◄───────────────────────────────────────┼─────── access_token ──────── │
     │                                         │                              │
```

### Implementation (Node.js)

```javascript
const crypto = require('crypto');

function generatePKCE() {
  const verifier = crypto.randomBytes(32).toString('base64url');
  const challenge = crypto.createHash('sha256').update(verifier).digest('base64url');
  return { verifier, challenge };
}

const pkce = generatePKCE();

const authUrl = `https://zoom.us/oauth/authorize?` +
  `response_type=code&` +
  `client_id=${CLIENT_ID}&` +
  `redirect_uri=${REDIRECT_URI}&` +
  `code_challenge=${pkce.challenge}&` +
  `code_challenge_method=S256`;

// Store pkce.verifier in session for callback
```

### Token Exchange with PKCE

```bash
POST https://zoom.us/oauth/token?grant_type=authorization_code&code={CODE}&redirect_uri={REDIRECT_URI}&code_verifier={VERIFIER}

Headers:
Authorization: Basic {Base64(ClientID:ClientSecret)}
```

---

## Deauthorization

When a user removes your app, Zoom sends a webhook to your Deauthorization Notification Endpoint URL.

### Webhook Event

```json
{
  "event": "app_deauthorized",
  "event_ts": 1740439732278,
  "payload": {
    "account_id": "ACCOUNT_ID",
    "user_id": "USER_ID",
    "signature": "SIGNATURE",
    "deauthorization_time": "2019-06-17T13:52:28.632Z",
    "client_id": "CLIENT_ID"
  }
}
```

### Requirements

- **Delete all associated user data** after receiving this event
- **Verify webhook signature** (use secret token, verification token deprecated Oct 2023)
- Only public apps receive deauthorization webhooks (not private/dev apps)

---

## Pre-Approval Flow

Some Zoom accounts require Marketplace admin pre-approval before users can authorize apps.

- Users can request pre-approval from their admin
- Account-level apps (admin scopes) require appropriate role permissions

---

## Active Apps Notifier (AAN)

In-meeting feature showing apps with real-time access to content.

- Displays icon + tooltip with app info, content type being accessed, approving account
- Supported: Zoom client 5.6.7+, Meeting SDK 5.9.0+

---

## OAuth Scopes

### Scope Types

| Type | Description | For |
|------|-------------|-----|
| **Classic scopes** | Legacy scopes (user, admin, master levels) | Existing apps |
| **Granular scopes** | New fine-grained scopes with optional support | New apps |

### Classic Scopes

For previously-created apps. Three levels:
- **User-level**: Access to individual user's data
- **Admin-level**: Account-wide access, requires admin role
- **Master-level**: For master-sub account setups, requires account owner

Full list: https://developers.zoom.us/docs/integrations/oauth-scopes/

### Granular Scopes

For new apps. Format: `<service>:<action>:<data_claim>:<access>`

| Component | Values |
|-----------|--------|
| **service** | `meeting`, `webinar`, `user`, `recording`, etc. |
| **action** | `read`, `write`, `update`, `delete` |
| **data_claim** | Data category (e.g., `participants`, `settings`) |
| **access** | empty (user), `admin`, `master` |

Example: `meeting:read:list_meetings:admin`

Full list: https://developers.zoom.us/docs/integrations/oauth-scopes-granular/

### Optional Scopes

Granular scopes can be marked as **optional** - users choose whether to grant them.

**Basic authorization** (uses build flow defaults):
```
https://zoom.us/oauth/authorize?response_type=code&client_id={CLIENT_ID}&redirect_uri={REDIRECT_URI}
```

**Advanced authorization** (custom scopes per request):
```
https://zoom.us/oauth/authorize?client_id={CLIENT_ID}&response_type=code&redirect_uri={REDIRECT_URI}&scope={required_scopes}&optional_scope={optional_scopes}
```

**Include previously granted scopes:**
```
https://zoom.us/oauth/authorize?...&include_granted_scopes&scope={additional_scopes}
```

### Migrating Classic to Granular

1. Manage > select app > edit
2. Scope page > Development tab > click **Migrate**
3. Review auto-assigned granular scopes, remove unnecessary, mark optional
4. Test
5. Production tab > click **Migrate**

**Notes:**
- No review needed if only migrating or reducing scopes
- Existing user tokens continue with classic scope values until re-authorization
- New users get granular scopes after migration

---

## Common Error Codes

| Code | Message | Solution |
|------|---------|----------|
| 4700 | Token cannot be empty | Check Authorization header has valid token |
| 4702/4704 | Invalid client | Verify Client ID and Client Secret |
| 4705 | Grant type not supported | Use: `account_credentials`, `authorization_code`, `urn:ietf:params:oauth:grant-type:device_code`, or `client_credentials` |
| 4706 | Client ID or secret missing | Add credentials to header or request params |
| 4709 | Redirect URI mismatch | Ensure redirect_uri matches app configuration exactly (including trailing slash) |
| 4711 | Refresh token invalid | Token scopes don't match client scopes |
| 4717 | App has been disabled | Contact Zoom support |
| 4733 | Code is expired | Authorization codes expire in 5 minutes - restart flow |
| 4734 | Invalid authorization code | Regenerate authorization code |
| 4735 | Owner of token does not exist | User was removed from account - re-authorize |
| 4741 | Token has been revoked | Use the most recent token from latest authorization |

See `references/oauth-errors.md` for complete error list.

---

## Quick Reference

| Flow | Grant Type | Token Expiry | Refresh |
|------|------------|--------------|---------|
| Account (S2S) | `account_credentials` | 1 hour | Request new token |
| User | `authorization_code` | 1 hour | Use refresh_token (90 day expiry) |
| Device | `urn:ietf:params:oauth:grant-type:device_code` | 1 hour | Use refresh_token (90 day expiry) |
| Client (Chatbot) | `client_credentials` | 1 hour | Request new token |

---

## Demo Guidance

If you build an OAuth demo app, document its runtime base URL in that demo project's own
README or `.env.example`, not in this shared skill.

## Resources

- **OAuth docs**: https://developers.zoom.us/docs/integrations/oauth/
- **S2S OAuth docs**: https://developers.zoom.us/docs/internal-apps/s2s-oauth/
- **PKCE blog**: https://developers.zoom.us/blog/pcke-oauth-with-postman-rest-api/
- **Classic scopes**: https://developers.zoom.us/docs/integrations/oauth-scopes/
- **Granular scopes**: https://developers.zoom.us/docs/integrations/oauth-scopes-granular/

---

## Integrated Index

_This section was migrated from `SKILL.md`._

## Quick Start Path

**If you're new to Zoom OAuth, follow this order:**

1. **Run preflight checks first** → [RUNBOOK.md](RUNBOOK.md)

2. **Choose your OAuth flow** → [concepts/oauth-flows.md](concepts/oauth-flows.md)
   - 4 flows: S2S (backend), User (SaaS), Device (no browser), Chatbot
   - Decision matrix: Which flow fits your use case?

3. **Understand token lifecycle** → [concepts/token-lifecycle.md](concepts/token-lifecycle.md)
   - **CRITICAL**: How tokens expire, refresh, and revoke
   - Common pitfalls: refresh token rotation

4. **Implement your flow** → Jump to examples:
   - Backend automation → [examples/s2s-oauth-redis.md](examples/s2s-oauth-redis.md)
   - SaaS app → [examples/user-oauth-mysql.md](examples/user-oauth-mysql.md)
   - Mobile/SPA → [examples/pkce-implementation.md](examples/pkce-implementation.md)
   - Device (TV/kiosk) → [examples/device-flow.md](examples/device-flow.md)

5. **Fix redirect URI issues** → [troubleshooting/redirect-uri-issues.md](troubleshooting/redirect-uri-issues.md)
   - Most common OAuth error: Redirect URI mismatch

6. **Implement token refresh** → [examples/token-refresh.md](examples/token-refresh.md)
   - Automatic middleware pattern
   - Handle refresh token rotation

7. **Troubleshoot errors** → [troubleshooting/common-errors.md](troubleshooting/common-errors.md)
   - Error code tables (4700-4741 range)
   - Quick diagnostic workflow

---

## Documentation Structure

```
oauth/
├── SKILL.md                           # Main skill overview
├── SKILL.md                           # This file - navigation guide
│
├── concepts/                          # Core OAuth concepts
│   ├── oauth-flows.md                # 4 flows: S2S, User, Device, Chatbot
│   ├── token-lifecycle.md            # Expiration, refresh, revocation
│   ├── pkce.md                       # PKCE security for public clients
│   ├── scopes-architecture.md        # Classic vs Granular scopes
│   └── state-parameter.md            # CSRF protection with state
│
├── examples/                          # Complete working code
│   ├── s2s-oauth-basic.md            # S2S OAuth minimal example
│   ├── s2s-oauth-redis.md            # S2S OAuth with Redis caching (production)
│   ├── user-oauth-basic.md           # User OAuth minimal example
│   ├── user-oauth-mysql.md           # User OAuth with MySQL + encryption (production)
│   ├── device-flow.md                # Device authorization flow
│   ├── pkce-implementation.md        # PKCE for SPAs/mobile apps
│   └── token-refresh.md              # Auto-refresh middleware pattern
│
├── troubleshooting/                   # Problem solving guides
│   ├── common-errors.md              # Error codes 4700-4741
│   ├── redirect-uri-issues.md        # Most common OAuth error
│   ├── token-issues.md               # Expired, revoked, invalid tokens
│   └── scope-issues.md               # Scope mismatch errors
│
└── references/                        # Reference documentation
    ├── oauth-errors.md                # Complete error code reference
    ├── classic-scopes.md              # Classic scope reference
    └── granular-scopes.md             # Granular scope reference
```

---

## By Use Case

### I want to automate Zoom tasks on my own account
1. [OAuth Flows](concepts/oauth-flows.md#server-to-server-s2s-oauth) - S2S OAuth explained
2. [S2S OAuth Redis](examples/s2s-oauth-redis.md) - Production pattern with Redis caching
3. [Token Lifecycle](concepts/token-lifecycle.md) - 1hr token, no refresh

### I want to build a SaaS app for other Zoom users
1. [OAuth Flows](concepts/oauth-flows.md#user-authorization-oauth) - User OAuth explained
2. [User OAuth MySQL](examples/user-oauth-mysql.md) - Production pattern with encryption
3. [Token Refresh](examples/token-refresh.md) - Automatic refresh middleware
4. [Redirect URI Issues](troubleshooting/redirect-uri-issues.md) - Fix most common error

### I want to build a mobile or SPA app
1. [PKCE](concepts/pkce.md) - Why PKCE is required for public clients
2. [PKCE Implementation](examples/pkce-implementation.md) - Complete code example
3. [State Parameter](concepts/state-parameter.md) - CSRF protection

### I want to build an app for devices without browsers (TV, kiosk)
1. [OAuth Flows](concepts/oauth-flows.md#device-authorization-flow) - Device flow explained
2. [Device Flow Example](examples/device-flow.md) - Complete polling implementation
3. [Common Errors](troubleshooting/common-errors.md) - Device-specific errors

### I'm building a Team Chat bot
1. [OAuth Flows](concepts/oauth-flows.md#client-authorization-chatbot) - Chatbot flow explained
2. [S2S OAuth Basic](examples/s2s-oauth-basic.md) - Similar pattern, different grant type
3. [Scopes Architecture](concepts/scopes-architecture.md) - Chatbot-specific scopes

### I'm getting redirect URI errors (4709)
1. [Redirect URI Issues](troubleshooting/redirect-uri-issues.md) - **START HERE!**
2. [Common Errors](troubleshooting/common-errors.md#4709-redirect-uri-mismatch) - Error details
3. [User OAuth Basic](examples/user-oauth-basic.md) - See correct pattern

### I'm getting token errors (4700-4741)
1. [Token Issues](troubleshooting/token-issues.md) - Diagnostic workflow
2. [Token Lifecycle](concepts/token-lifecycle.md) - Understand expiration
3. [Token Refresh](examples/token-refresh.md) - Implement auto-refresh
4. [Common Errors](troubleshooting/common-errors.md) - Error code tables

### I'm getting scope errors (4711)
1. [Scope Issues](troubleshooting/scope-issues.md) - Mismatch causes
2. [Scopes Architecture](concepts/scopes-architecture.md) - Classic vs Granular
3. [Classic Scopes](references/classic-scopes.md) - Complete scope reference
4. [Granular Scopes](references/granular-scopes.md) - Granular scope reference

### I need to refresh tokens
1. [Token Lifecycle](concepts/token-lifecycle.md#refresh-strategy) - When to refresh
2. [Token Refresh](examples/token-refresh.md) - Middleware pattern
3. [Token Issues](troubleshooting/token-issues.md#refresh-token-problems) - Common mistakes

### I want to understand the difference between Classic and Granular scopes
1. [Scopes Architecture](concepts/scopes-architecture.md) - **Complete comparison**
2. [Classic Scopes](references/classic-scopes.md) - `resource:level` format
3. [Granular Scopes](references/granular-scopes.md) - `service:action:data_claim:access` format

### I need to secure my OAuth implementation
1. [PKCE](concepts/pkce.md) - Public client security
2. [State Parameter](concepts/state-parameter.md) - CSRF protection
3. [User OAuth MySQL](examples/user-oauth-mysql.md#token-encryption) - Token encryption at rest

### I want to migrate from JWT app to S2S OAuth
1. [S2S OAuth Redis](examples/s2s-oauth-redis.md) - Modern replacement
2. [Token Lifecycle](concepts/token-lifecycle.md) - Different token behavior

> **Note**: JWT App Type was deprecated in June 2023. Migrate to S2S OAuth for server-to-server automation.

---

## Most Critical Documents

### 1. OAuth Flows (DECISION DOCUMENT)
**[concepts/oauth-flows.md](concepts/oauth-flows.md)**

Understand which of the 4 flows to use:
- **S2S OAuth**: Backend automation (your account)
- **User OAuth**: SaaS apps (users authorize you)
- **Device Flow**: Devices without browsers
- **Chatbot**: Team Chat bots only

### 2. Token Lifecycle (MOST COMMON ISSUE)
**[concepts/token-lifecycle.md](concepts/token-lifecycle.md)**

99% of OAuth issues stem from misunderstanding:
- Token expiration (1 hour for all flows)
- Refresh token rotation (must save new refresh token)
- Revocation behavior (invalidates all tokens)

### 3. Redirect URI Issues (MOST COMMON ERROR)
**[troubleshooting/redirect-uri-issues.md](troubleshooting/redirect-uri-issues.md)**

Error 4709 ("Redirect URI mismatch") is the #1 OAuth error.
Must match EXACTLY (including trailing slash, http vs https).

---

## Key Learnings

### Critical Discoveries:

1. **Refresh Token Rotation**
   - Each refresh returns a NEW refresh token
   - Old refresh token becomes invalid
   - Failure to save new token causes 4735 errors
   - See: [Token Refresh](examples/token-refresh.md)

2. **S2S OAuth Uses Redis, User OAuth Uses Database**
   - S2S: Single token for entire account → Redis (ephemeral)
   - User: Per-user tokens → Database (persistent)
   - See: [S2S OAuth Redis](examples/s2s-oauth-redis.md) vs [User OAuth MySQL](examples/user-oauth-mysql.md)

3. **Redirect URI Must Match EXACTLY**
   - Trailing slash matters: `/callback` ≠ `/callback/`
   - Protocol matters: `http://` ≠ `https://`
   - Port matters: `:3000` ≠ `:3001`
   - See: [Redirect URI Issues](troubleshooting/redirect-uri-issues.md)

4. **PKCE Required for Public Clients**
   - Mobile apps CANNOT keep secrets
   - SPAs CANNOT keep secrets
   - PKCE prevents authorization code interception
   - See: [PKCE](concepts/pkce.md)

5. **State Parameter Prevents CSRF**
   - Generate random state before redirect
   - Store in session
   - Verify on callback
   - See: [State Parameter](concepts/state-parameter.md)

6. **Token Storage Must Be Encrypted**
   - NEVER store tokens in plain text
   - Use AES-256 minimum
   - See: [User OAuth MySQL](examples/user-oauth-mysql.md#token-encryption)

7. **JWT App Type is Deprecated (June 2023)**
   - No new JWT apps can be created
   - Existing apps still work but will eventually be sunset
   - Migrate to S2S OAuth or User OAuth

8. **Scope Levels Determine Authorization Requirements**
   - No suffix (user-level): Any user can authorize
   - `:admin`: Requires admin role
   - `:master`: Requires account owner (multi-account)
   - See: [Scopes Architecture](concepts/scopes-architecture.md)

9. **Authorization Codes Expire in 5 Minutes**
   - Exchange code for token immediately
   - Don't cache authorization codes
   - See: [Token Lifecycle](concepts/token-lifecycle.md#authorization-code-expiration)

10. **Device Flow Requires Polling**
    - Poll at interval returned by `/devicecode` (usually 5s)
    - Handle `authorization_pending`, `slow_down`, `expired_token`
    - See: [Device Flow](examples/device-flow.md)

---

## Quick Reference

### "Which OAuth flow should I use?"
→ [OAuth Flows](concepts/oauth-flows.md)

### "Redirect URI mismatch error (4709)"
→ [Redirect URI Issues](troubleshooting/redirect-uri-issues.md)

### "Token expired or invalid"
→ [Token Issues](troubleshooting/token-issues.md)

### "Refresh token invalid (4735)"
→ [Token Refresh](examples/token-refresh.md) - Must save new refresh token

### "Scope mismatch error (4711)"
→ [Scope Issues](troubleshooting/scope-issues.md)

### "How do I secure my OAuth app?"
→ [PKCE](concepts/pkce.md) + [State Parameter](concepts/state-parameter.md)

### "How do I implement auto-refresh?"
→ [Token Refresh](examples/token-refresh.md)

### "What's the difference between Classic and Granular scopes?"
→ [Scopes Architecture](concepts/scopes-architecture.md)

### "What error code means what?"
→ [Common Errors](troubleshooting/common-errors.md)

---

## Document Version

Based on **Zoom OAuth API v2** (2024+)

**Deprecated:** JWT App Type (June 2023)

---

**Happy coding!**

Remember: Start with [OAuth Flows](concepts/oauth-flows.md) to understand which flow fits your use case!

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
