# 共同閲覧SDK

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/cobrowse-sdk/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/cobrowse-sdk/SKILL.md`

## 定義情報

- 登録名　`zoom-cobrowse-sdk`
- 用途　「Zoom Cobrowse SDK のリファレンススキル。ブラウザの共同閲覧、注釈ツール、プライバシーマスク、リモートアシスト、またはPINベースのセッション共有を実施する際に、コラボレーションサポートワークフローにルーティングした後に使用します。」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「眉毛」
  - 「co-browse」のイメージ
  - 「コラボレーションブラウジング」
  - 「エージェントアシスト」
  - 「顧客サポート画面共有」
  - 「Zoomレンズ」


# Zoomレンズの共同ブラウズSDK - Web開発

ZoomコブラウズSDKでWeb上での共同閲覧のための背景参照。サポートワークフローが明確で、実装詳細が必要です。

**公式ドキュメント**: https://developers.zoom.us/docs/cobrowse-sdk/  
**API リファレンス**: https://marketplacefront.zoom.us/sdk/cobrowse/  
**クイックスタートリポジトリ**: https://github.com/zoom/CobrowseSDK-Quickstart  
**Authエンドポイント サンプル**: https://github.com/zoom/cobrowsesdk-auth-endpoint-sample

## クイックリンク

**Cobrowse SDK の新しい方法は?このパスをフォローしてください。**

1. [ガイドを始める](get-started.md) - 認証情報から最初のセッションへの完全セットアップ
2. [セッションライフサイクル](concepts/session-lifecycle.md) - 顧客とエージェントの流れを理解する
3. [JWT認証](concepts/jwt-authentication.md) - トークン生成とセキュリティ
4. [顧客統合](examples/customer-integration.md) - SDKをWebサイトに統合
5. [エージェントの統合](examples/agent-integration.md) - エージェントポータル(iframeまたはnpm)の設定

**コアコンセプト:**
- [2つのロールパターン](concepts/two-roles-pattern.md) - 顧客対代理店アーキテクチャ
- [セッションライフサイクル](concepts/session-lifecycle.md) - PIN生成、接続、再接続
- [JWT認証](concepts/jwt-authentication.md) - SDKキーとAPIキー、 role_type , 請求
- [配布方法](concepts/distribution-methods.md) - CDN 対 npm (BYOP)

**フィーチャー:**
- [注釈ツール](examples/annotations.md) - 図面、強調、ポインターツール
- [プライバシーのマスキング](examples/privacy-masking.md) - エージェントから機密フィールドを隠す
- [リモートアシスト](examples/remote-assist.md) - エージェントは顧客のページをスクロールすることができます
- [マルチタブの持続性](examples/multi-tab-persistence.md) - セッションはタブを越え続ける
- [BYOPモード](examples/byop-custom-pin.md) - 独自のPINをnpm統合で持ち込む

**トラブルシューティング:**
- [よくある問題](troubleshooting/common-issues.md) - 迅速な診断とソリューション
- [エラーコード](troubleshooting/error-codes.md) - 完全なエラー参照
- [コールスとCSP](troubleshooting/cors-csp.md) - 十字オリジンとセキュリティポリシーの設定
- [ブラウザの互換性](troubleshooting/browser-compatibility.md) - サポートされているブラウザと制限
- [5分ランブック](RUNBOOK.md) - ディープデバッグ前の高速プリフライトチェック

**参照:**
- [API リファレンス](references/api-reference.md) - SDK の完全メソッドとイベント
- [設定の参照](references/settings-reference.md) - すべての初期設定
- **統合インデックス** - このファイルで下のセクションを参照してください。

## SDK の概要

ZoomレンズのコブラウスSDKは、以下の機能を提供するJavaScriptライブラリです。

- **リアルタイムの共同ブラウジング** : エージェントは、顧客のブラウザの動作がライブ表示
- **PINベースのセッション** : 顧客からエージェント接続用の6桁のPINをセキュアに
- **注釈ツール** : 図面、強調表示、消火ペン、長方形、カラーピッカー
- **プライバシーのマスキング** : 敏感なフォームフィールドのCSSセレクターベースマスク
- **リモートアシスト** : エージェントは、お客様のページをスクロールすることができます(同意がある場合)
- **マルチタブの持続性** : お客様が新しいタブを開くとセッションが継続
- **自動再接続** : セッションはページからリフレッシュ(約2分)
- **セッションイベント** : セッション状態の変化をリアルタイムで行うイベント
- **HTTPS 必須** : セキュアな接続(HTTPはループバック/ローカル開発ホストのみで動作します)
- **プラグインなし** : 純正JavaScript、ブラウザの拡張機能は必要ありません。

## 二つの役割のアーキテクチャ

Cobrowse には **2つの異なる役割** があり、それぞれに異なる統合パターンがあります。

| 役割 | role_type | 統合統合 | JWT 必須 | 目的 |
|------|-----------|-------------|--------------|---------|
| **顧客サービス** | 1 | ウェブサイトの統合(CDNまたはnpm) | はい | ブラウザセッションを共有するユーザー |
| **エージェント** | 2 | Iframe(CDN) または npm (BYOPのみ) | はい | 顧客を見下ろすサポートスタッフ |

**主要インサイト** : お客様、代理人様が利用する **異なる統合方法** だが、同一のJWT認証パターン。

## この最初の(気候)を読む

顧客/エージェントのデモでは、お客様SDKイベント`pincode_updated`からPINをユーザーインターフェイスのみピンに処理します。

- UI にラベルを付けられた値を 1 つ表示します(例: **サポートPIN** )。
- エージェントの参加に同じPINを使用する。
- バックエンドの事前スタートレコードからユーザへプロビジョニング/デバッグPINを明示しないでください。

これらのルールが無視されている場合、エージェントデスクはしばしば`Pincode is not found` / コード`30308`で失敗します。

### 典型的な生産の流れ(最も共通)

これは、ほとんどのチームが最初に実装するフローであり、通常はデモで期待しているユーザーです。

1. **顧客セッション開始** (`role_type=1`)
   - バックエンドの作成/レコードセッション
   - バックエンドは顧客JWTを返します
   - 顧客SDKが起動し、PINを受け取る
2. **エージェントが2つ目の参加** (`role_type=2`)
   - 代理店は顧客のPINを書き入れます
   - バックエンドはPINとセッション状態を検証します
   - バックエンドのリターンエージェント JWT
   - エージェントはZoom-hostedデスクiframe(またはBYOPのカスタムnpmエージェントUI)を開きます。

デモが一般的な「セッション」ユーザーのみを持っている場合、実際の共同作業では不完全な。

## 前提条件

### プラットフォームの要件

- **サポートされているブラウザ**:
  - クロム80+ ✓
  - Firefox 78 + ✓
  - サファリ14 + ✓
  - エッジ 80 + ✓
  - Internet Explorer なし (サポートされていません)

- **ネットワーク要件**:
  - HTTPS が必要 (HTTP は、ループバック/ローカル開発ホストのみで動作します)
  - クロスオリジンリクエストをリクエストできるようにする `*.zoom.us`
  - CSPヘッダーはZoomドメインを許可する必要があります(参照) [CORSおよびCSPガイド](troubleshooting/cors-csp.md) )

- **サードパーティクッキー**:
  - サードパーティ製のクッキーがリフレッシュ接続できるようにする必要があります
  - プライバシーモードは特定の機能を制限する場合があります

### Zoomアカウントの要件

1. **Zoomワークプレイスアカウント** SDK ユニバーサルクレジット付き
2. **ビデオSDKアプリ** Zoomマーケットプレイスで作成
3. **共同参照SDKの資格** アプリの「Cobrowse」タブから

**注意:** : 共同ブラウスSDKは**ビデオSDKの特徴**(別売品ではありません)です。

### 認証情報

Zoomマーケットプレイス→ビデオSDKアプリ→コブラウスタブから**4 認証情報**を受け取ります。

| 資格情報 | 種類 | のために使用される | 万博安全? |
|------------|------|----------|----------------|
| **SDKキー** | パブリック | CDN URL、JWT `app_key` クレーム | ✓ はい(クライアント側) |
| **SDK シークレット** | プロモーション | サイン JWTs | ∙ いいえ (サーバー側のみ) |
| **APIキー** | プロモーション | REST API 呼び出し (オプション) | ∙ いいえ (サーバー側のみ) |
| **API シークレット** | プロモーション | REST API 呼び出し (オプション) | ∙ いいえ (サーバー側のみ) |

**重要なポイント** : SDK Key は **パブリック** (CDN URL に埋め込まれていますが、SDK Secret は **決してない** をクライアント側で公開する必要があります。

## 最初の手順

### ステップ1:SDK認証情報を入手

1. 行き方 [Zoomマーケットプレイス](https://marketplace.zoom.us/)
2. 開封する **ビデオSDKアプリ** (または作成)
3. **パンフレット**タブに移動
4. 資格情報をコピー:
   - SDKキー
   - SDK シークレット
   - APIキー(オプション)
   - API の秘密(任意)

### ステップ2:トークンサーバーを設定する

サーバ側エンドポイントをデプロイしてJWTを生成する。公式サンプルを使用する:

``````text
git clone https://github.com/zoom/cobrowsesdk-auth-endpoint-sample.git
cd cobrowsesdk-auth-endpoint-sample
npm install

# .envファイルを作成する
cat > .env << EOF
ZOOM_SDK_KEY=your_sdk_key_here
ZOOM_SDK_SECRET=your_sdk_secret_here
PORT=4000
EOF

npm start
``````

**トークンエンドポイント:**
``````text
// ポスト https://YOUR_TOKEN_SERVICE_BASE_URL
{
  "role": 1,           // 1 = 顧客、2 = 代理店
  "userId": "user123",
  "userName": "John Doe"
}

// 応答
{
  "token": "eyJhbGciOiJIUzI1NiIs..."
}
``````

### ステップ3:顧客側統合(CDN)

``````text
<!DOCTYPE html>
<html>
<head>
  <title>Customer - Cobrowse Demo</title>
  <script type="module">
    const ZOOM_SDK_KEY = 'YOUR_SDK_KEY';
    
    // CDN から SDK をロードする
    (function(r, a, b, f, c, d) {
      r[f] = r[f] || { init: function() { r.ZoomCobrowseSDKInitArgs = arguments }};
      var fragment = a.createDocumentFragment();
      function loadJs(url) {
        c = a.createElement(b);
        d = a.getElementsByTagName(b)[0];
        c["async"] = false;
        c.src = url;
        fragment.appendChild(c);
      }
      loadJs(`https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js/2.13.2`);
      d.parentNode.insertBefore(fragment, d);
    })(window, document, "script", "ZoomCobrowseSDK");
  </script>
</head>
<body>
  <h1>Customer Support</h1>
  <button id="cobrowse-btn" disabled>Loading...</button>
  
  <!-- Sensitive fields - will be masked from agent -->
  <label>SSN: <input type="text" class="pii-mask" placeholder="XXX-XX-XXXX"></label>
  <label>Credit Card: <input type="text" class="pii-mask" placeholder="XXXX-XXXX-XXXX-XXXX"></label>
  
  <script type="module">
    let sessionRef = null;
    
    const settings = {
      allowAgentAnnotation: true,
      allowCustomerAnnotation: true,
      piiMask: {
        maskCssSelectors: ".pii-mask",
        maskType: "custom_input"
      }
    };
    
    ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
      if (success) {
        sessionRef = session;
        
        // PINコードを聴く
        session.on("pincode_updated", (payload) => {
          console.log("PIN Code:", payload.pincode);
          // 重要:これはPINの代理店が使用すべきです
          alert(`Share this PIN with agent: ${payload.pincode}`);
        });
        
        // セッションイベントを聴く
        session.on("session_started", () => console.log("Session started"));
        session.on("agent_joined", () => console.log("Agent joined"));
        session.on("agent_left", () => console.log("Agent left"));
        session.on("session_ended", () => console.log("Session ended"));
        
        document.getElementById("cobrowse-btn").disabled = false;
        document.getElementById("cobrowse-btn").innerText = "Start Cobrowse Session";
      } else {
        console.error("SDK init failed:", error);
      }
    });
    
    document.getElementById("cobrowse-btn").addEventListener("click", async () => {
      // サーバーからJWTをフェッチ
      const response = await fetch("https://YOUR_TOKEN_SERVICE_BASE_URL", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 1,
          userId: "customer_" + Date.now(),
          userName: "Customer"
        })
      });
      const { token } = await response.json();
      
      // 共同セッションを開始
      sessionRef.start({ sdkToken: token });
    });
  </script>
</body>
</html>
``````

### ステップ4:エージェントサイドインテグレーション(Iframe)

``````text
<!DOCTYPE html>
<html>
<head>
  <title>Agent Portal</title>
</head>
<body>
  <h1>Agent Portal</h1>
  <iframe 
    id="agent-iframe"
    width="1024" 
    height="768"
    allow="autoplay *; camera *; microphone *; display-capture *; geolocation *;"
  ></iframe>
  
  <script>
    async function connectAgent() {
      // サーバーからJWTをフェッチ
      const response = await fetch("https://YOUR_TOKEN_SERVICE_BASE_URL", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 2,
          userId: "agent_" + Date.now(),
          userName: "Support Agent"
        })
      });
      const { token } = await response.json();
      
      // Zoomエージェントポータルをロード
      const iframe = document.getElementById("agent-iframe");
      iframe.src = `https://us01-zcb.zoom.us/sdkapi/zcb/frame-templates/desk?access_token=${token}`;
    }
    
    connectAgent();
  </script>
</body>
</html>
``````

### ステップ5:統合をテストして下さい

1. 開いている **2つの別々のブラウザ** (またはincognito + 通常)
2. **顧客ブラウザ** : 顧客ページを開き、「コールブラウスセッションの開始」をクリックします。
3. **顧客ブラウザ** : 表示されている6桁のPINに注意
4. **エージェントブラウザ** : エージェントページを開き、PINコードを入力してください
5. **ブラウザのどちらでも** : セッションが接続し、エージェントは顧客のページを見ることができます
6. **試験機能** : 注釈、データマスク、リモートアシスト

## 主な機能

### 1. 注釈ツール

顧客とエージェントの両方が共有画面に描画できます。

``````text
const settings = {
  allowAgentAnnotation: true,      // エージェントは描画できます
  allowCustomerAnnotation: true    // 顧客は引くことができます
};
``````

**利用可能なツール**:
- ペン(永続)
- 洗濯用ペン(4秒後には消える)
- レクタン
- 色のピッカー
- セライヤー
- Undo/Redo

### 2.プライバシーのマスキング

CSSセレクターを使用してエージェントから機密フィールドを隠します。

``````text
const settings = {
  piiMask: {
    maskType: "custom_input",           // マスクの特定の分野
    maskCssSelectors: ".pii-mask, #ssn", // CSSセレクター
    maskHTMLAttributes: "data-sensitive=true" // HTML属性
  }
};
``````

**マスク対応**:
- テキストノード ✓
- フォーム入力 ✓
- 要素の選択 ✓
- ↑(未対応)
- リンク † (サポートされていない)

### 3. リモート・アシスト

エージェントは、顧客のページをスクロールすることができます。

``````text
const settings = {
  remoteAssist: {
    enable: true,
    enableCustomerConsent: true,        // 顧客承認が必要
    remoteAssistTypes: ['scroll_page'], // スクロールのみサポート
    requireStopConfirmation: false      // 停止時の確認
  }
};
``````

### 4. 多タブセッションの永続性

セッションは、お客様が新しいタブを開くときに継続します。

``````text
const settings = {
  multiTabSessionPersistence: {
    enable: true,
    stateCookieKey: '$$ZCB_SESSION$$'  // Cookieキー(base64エンコード)
  }
};
``````

## セッションライフサイクル

### 顧客の流れ

1. **SDKをロードする** → CDNスクリプトロード `ZoomCobrowseSDK`
2. **初期化** → `ZoomCobrowseSDK.init(settings, callback)`
3. **フェッチ JWT** → サーバからトークンをリクエストする ( role_type =1)
4. **セッション開始** → `session.start({ sdkToken })`
5. **PIN の発生** → `pincode_updated` イベントの火
6. **PIN をシェアする** → 顧客は6桁のPINをエージェントに付与します
7. **エージェントが参加** → `agent_joined` イベントの火
8. **セッション活動** → リアルタイム同期が始まります
9. **終了セッション** → `session.end()` またはエージェントの葉

### エージェントフロー

1. **フェッチ JWT** → サーバからトークンをリクエストする ( role_type = 2)
2. **Iframe をロードする** → トークンでエージェントポータルをZoomするポイント
3. **PIN を入力して下さい** → エージェントは顧客の6桁のPINを入力
4. **接続する** → `session_joined` イベントの火
5. **セッションを見る** → エージェントは、顧客のブラウザを参照
6. **ツールを使用する** → 注釈、リモートアシスト、Zoom
7. **セッションを休止** → 「参照」ボタンをクリック

### セッションの回復(自動再接続)

お客様がページを更新する場合:

``````text
ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
  if (success) {
    const sessionInfo = session.getSessionInfo();
    
    // セッションが回復可能かどうかをチェック
    if (sessionInfo.sessionStatus === 'session_recoverable') {
      session.join();  // 前のセッションを自動で繰り返す
    } else {
      // 新規セッションの開始
      session.start({ sdkToken });
    }
  }
});
``````

**回復ウィンドウ** : 2分後、2分後には、セッション終了となります。

## 重要なゴッチャとベストプラクティス

### ⚠️ CRITICAL:SDKの秘密はサーバー側をとどまる必要があります

**問題** : 開発者は、多くの場合、フロントエンドコードでSDKシークレットを埋め込む。

**解決方法**:
- ✓ **SDKキー** → 安全に露出(CDN URLに埋め込まれる)
- ❷ **SDK シークレット** → 決して割増しないで下さい(JWTのサーバー側への署名)

``````text
// 〇 WRONG - フロントエンドで露出した秘密
const jwt = signJWT(payload, 'YOUR_SDK_SECRET');  // セキュリティリスク!

// ✅ CORRECT - 秘密はサーバーに滞在
const response = await fetch('/api/token', {
  method: 'POST',
  body: JSON.stringify({ role: 1, userId, userName })
});
const { token } = await response.json();
``````

### SDKキーとAPIキー(Different Purpose!)

| 資格情報 | のために使用される | JWT クラリム |
|------------|----------|-----------|
| **SDKキー** | CDN URL, JWT `app_key` | `app_key: "SDK_KEY"` |
| **APIキー** | REST API 呼び出し (オプション) | JWT では使用していません |

**共通の間違い** : JWT `app_key` のSDKキーの代わりに API キーを使用する。

### セッション制限

| 制限なし | バリュー | どんなハッペン |
|-------|-------|--------------|
| セッションごとの顧客 | 1 | エラー1012: `SESSION_CUSTOMER_COUNT_LIMIT` |
| セッションごとのエージェント | 5 | エラー1013: `SESSION_AGENT_COUNT_LIMIT` |
| ブラウザごとのアクティブセッション | 1 | エラー1004: `SESSION_COUNT_LIMIT` |
| PINコードの長さ | 10 文字 最高 | エラー1008: `SESSION_PIN_INVALID_FORMAT` |

### セッションタイムアウト・行動

| イベント情報 | タイムアウト | どんなハッペン |
|-------|---------|--------------|
| 顧客を待っている代理店 | 3分 | セッション終了自動的に |
| ページの更新再接続 | 所要時間:2分 | 再接続されていない場合は、セッション終了 |
| 接続の試みの再連結 | 2 回最大 | セッション終了後2回失敗した試み |

### HTTPS の要求

**問題** : HTTPサイトにSDKが読み込まれません。

**解決方法**:
- 生産: HTTPS を使用 ✓
- 開発:ローカルHTTPテスト用のループバックホストを使用する ✓
- 開発: 必要に応じて、信頼できる/自己署名された証明書でローカル HTTPS エンドポイントを使用する ✓

### サードパーティのCookieが必要

**問題** : 再接続が機能しない問題を修正

**解決方法** : ブラウザの設定でサードパーティのCookieを有効にします。

**感染したシナリオ**:
- ブラウザのプライバシーモード
- 「クロスサイトトラッキング防止」機能搭載のSafari
- 「サードパーティのクッキーをブロック」を有効にしてChrome

### 配布方法 混入

| メソッド | ユースケース | エージェントの統合 | BYOP 必須 |
|--------|----------|-------------------|---------------|
| **CDN** | ほとんどのユースケース | Zoomホスト型iframe | いいえ(自動PIN) |
| **日 時** | カスタムエージェントUI、フルコントロール | カスタムnpmの統合 | はい (必須) |

**主要インサイト** : ご希望の場合 **日 時** 統合、あなた **必須 必須** BYOP(独自のPIN)モードを使用する。

### クロスオリジンIframe処理

**問題** : 共同ブラウザはクロスオリジンのiframeでは動作しません。

**解決方法** : SDK のスニペットをクロスオリジンの iframe に注入します。

``````text
<script>
const ZOOM_SDK_KEY = "YOUR_SDK_KEY_HERE";

(function(r,a,b,f,c,d){r[f]=r[f]||{init:function(){r.ZoomCobrowseSDKInitArgs=arguments}};
var fragment=a.createDocumentFragment();function loadJs(url) {c=a.createElement(b);d=a.getElementsByTagName(b)[0];c.async=false;c.src=url;fragment.appendChild(c);};
loadJs('https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js');d.parentNode.insertBefore(fragment,d);})(window,document,'script','ZoomCobrowseSDK');
</script>
``````

**同じオリジンのiframes** : 追加のセットアップは必要ありません。

## 既知の制限

### 同期制限

**同期しない**:
- HTML5 キャンバス要素
- WebGL コンテンツ
- オーディオとビデオの要素
- 影のダム
- キャンバスでレンダリングされるPDF
- Web コンポーネント

**部分的に同期**:
- ドロップダウンボックス(選択した結果のみ)
- 日式ピッカー(選択した結果のみ)
- カラーピッカー(選択した結果のみ)

### レンダリング制限

- 高解像度画像は圧縮される場合があります
- 異なる画面サイズは、CSSメディアのクエリの違いを引き起こす可能性があります
- クロスオリジン画像はレンダリングできません(CORS制限)
- クロスオリジンフォントはレンダリングできません(CORS制限)

### マスキング制限

**対応機種**:
- テキストノード ✓
- フォーム入力 ✓
- 要素の選択 ✓

**未対応**:
- `&lt;img>` 要素 なし
- リンク集

## 完全なドキュメントライブラリ

こちらのスキルは、カテゴリー別にまとめた総合ガイドを含みます。

### コアコンセプト
- [2つのロールパターン](concepts/two-roles-pattern.md) - 顧客対代理店アーキテクチャ
- [セッションライフサイクル](concepts/session-lifecycle.md) - スタートから終了までの完全フロー
- [JWT認証](concepts/jwt-authentication.md) - トークン構造と署名
- [配布方法](concepts/distribution-methods.md) - CDN 対 npm (BYOP)

### 使用例
- [顧客統合](examples/customer-integration.md) - 顧客側のセットアップを完了して下さい
- [エージェントの統合](examples/agent-integration.md) - Iframe と npm エージェントのセットアップ
- [注釈](examples/annotations.md) - 描画ツールの設定
- [プライバシーのマスキング](examples/privacy-masking.md) - フィールドマスクパターン
- [リモートアシスト](examples/remote-assist.md) - エージェントページ制御
- [マルチタブの持続性](examples/multi-tab-persistence.md) - 十字タブセッション
- [BYOPカスタムPIN](examples/byop-custom-pin.md) - カスタムPINコード

### 参考資料
- [API リファレンス](references/api-reference.md) - SDK の完全メソッドとイベント
- [設定の参照](references/settings-reference.md) - すべての初期設定
- [エラーコード](references/error-codes.md) - 完全なエラー参照
- [セッションイベント](references/session-events.md) - すべてのイベントタイプ

### 問題への対処
- [よくある問題](troubleshooting/common-issues.md) - クイック診断
- [エラーコード](troubleshooting/error-codes.md) - エラーコード参照
- [コールスとCSP](troubleshooting/cors-csp.md) - 異国間設定
- [ブラウザの互換性](troubleshooting/browser-compatibility.md) - ブラウザのサポート

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/cobrowse-sdk/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/cobrowse/
- **クイックスタートレポ**: https://github.com/zoom/CobrowseSDK-Quickstart
- **Authエンドポイント サンプル**: https://github.com/zoom/cobrowsesdk-auth-endpoint-sample
- **フォーラム**: https://devforum.zoom.us/
- **開発者ブログ**: https://developers.zoom.us/blog/?category=zoom-cobrowse-sdk

---

**助けを必要として下さいか。** 統合インデックスセクションで、完全なナビゲーションが始まります。

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

**Cobrowse SDK のドキュメントをすべて完全に管理するナビゲーションガイドです。**

## スタート(スタート!)

ZoomレンズのコブラウズSDKに新しい場合は、この学習パスに従ってください。

1. [SKILL.md](SKILL.ja.md) - 概要とクイックスタート
2. [5分ランブック](RUNBOOK.md) - 一般的な障害の優先チェック
3. [ガイドを始める](get-started.md) - 資格情報から最初のセッションへのステップバイステップのセットアップ
4. [セッションライフサイクル](concepts/session-lifecycle.md) - 完全な顧客および代理店の流れを理解する
5. [顧客統合](examples/customer-integration.md) - SDKをWebサイトに統合
6. [エージェントの統合](examples/agent-integration.md) - エージェントポータルの設定

## コアコンセプト

理解する必要がある基礎概念:

- [2つのロールパターン](concepts/two-roles-pattern.md) - 顧客( role_type =1)対代理店( role_type = 2)アーキテクチャ
- [セッションライフサイクル](concepts/session-lifecycle.md) - 完全な流れ: init → 開始→ PIN → 接続 → 終了
- [JWT認証](concepts/jwt-authentication.md) - トークン構造、署名、SDKキーとAPIキー
- [配布方法](concepts/distribution-methods.md) - CDN 対 npm (BYOP モード)

## 事例・パターン

一般的なシナリオのための完全な作業例:

### セッション管理
- [顧客統合](examples/customer-integration.md) - 顧客側の実装(CDNとnpm)を完了
- [エージェントの統合](examples/agent-integration.md) - Iframeとnpmエージェントのセットアップパターン
- [セッションイベント](examples/session-events.md) - セッションライフサイクルイベントをすべて処理する
- [自動再接続](examples/auto-reconnection.md) - ページのリフレッシュとセッションの回復

### 仕様
- [注釈ツール](examples/annotations.md) - 図面、強調表示、消火ペンを有効にする
- [プライバシーのマスキング](examples/privacy-masking.md) - CSSセレクターでマスクの敏感なフィールド
- [リモートアシスト](examples/remote-assist.md) - エージェントは顧客のページをスクロールすることができます
- [マルチタブの持続性](examples/multi-tab-persistence.md) - セッションはブラウザタブを経由して継続します
- [BYOPカスタムPIN](examples/byop-custom-pin.md) - 独自のPINをnpm統合で持ち込む

## 参考資料

API と設定の参照を補完します。

### SDK リファレンス
- [API リファレンス](references/api-reference.md) - すべてのSDKメソッドとインターフェイス
  - ZoomレンズクロースSDK.init()
  - session.start() の
  - セッション.join()
  - session.end() の
  - session.on() の
  - session.getSessionInfo() のセッション

- [設定の参照](references/settings-reference.md) - すべての初期設定
  - allowAgentAnnotation
  - allowCustomerAnnotation
  - piiMask
  - remoteAssist
  - multiTabSessionPersistence

- [セッションイベント 参照](references/session-events.md) - すべてのイベントタイプ
  - pincode_updated
  - session_started
  - session_ended
  - agent_joined
  - agent_left
  - session_error
  - session_reconnecting
  - remote_assist_started
  - remote_assist_stopped

### エラー参照
- [エラーコード](references/error-codes.md) - 完全なエラーコード参照
  - 1001-1017: セッションエラー
  - 2001: トークンエラー
  - 9999: サービスエラー

### 公式ドキュメント
- [スタート](references/get-started.md) - 公式のドキュメントが始まりました(クローリング)
- [仕様](references/features.md) - 公式機能のドキュメント(クローリング)
- [認可](references/authorization.md) - 公式JWT認証文書(クローリング)
- [API ドキュメント](references/api.md) - クローリングされたAPIリファレンスドキュメント

## 問題への対処

速い診断および共通の問題の決断:

- [よくある問題](troubleshooting/common-issues.md) - 頻繁な問題のためのクイック修正
  - SDK はロードしません
  - トークン生成が失敗する
  - エージェントは接続できません
  - マスクされていないフィールド
  - セッションはリフレッシュ後に再接続しません

- [エラーコード](troubleshooting/error-codes.md) - エラーコードの検索とソリューション
  - セッション開始/後続失敗 (1001, 1011, 1016)
  - セッション制限エラー (1002, 1004, 1012, 1013, 1015)
  - PINコードエラー(1006、1008、1009、1010)
  - トークンエラー (2001)

- [コールスとCSP](troubleshooting/cors-csp.md) - 異教とコンテンツセキュリティポリシーのセットアップ
  - Access-Control-Allow-Origin ヘッダー
  - コンテンツセキュリティポリシーヘッダー
  - クロスオリジンiframe取り扱い
  - 同じオリジンのiframe処理

- [ブラウザの互換性](troubleshooting/browser-compatibility.md) - ブラウザの要件と制限
  - 対応ブラウザ(Chrome 80+、Firefox 78+、Safari 14+、Edge 80+)
  - Internet Explorer がサポートされていません
  - プライバシーモード制限
  - サードパーティのクッキー要件

## 使用事例

何をしようとしているかでドキュメントを検索します。

### いう...

**初めてのコブラウズを設定します。**
- [ガイドを始める](get-started.md)
- [JWT認証](concepts/jwt-authentication.md)
- [顧客統合](examples/customer-integration.md)
- [エージェントの統合](examples/agent-integration.md)

**アノテーションツールを追加します。**
- [注釈ツール例](examples/annotations.md)
- [設定の参照 - allowAgentAnnotation](references/settings-reference.md)
- [設定の参照 - allowCustomerAnnotation](references/settings-reference.md)

**エージェントから機密データを隠す:**
- [プライバシーのマスキング例](examples/privacy-masking.md)
- [設定の参照 - piiMask](references/settings-reference.md)

**エージェントは顧客のページを制御してみましょう:**
- [リモートアシスト例](examples/remote-assist.md)
- [設定の参照 - RemoteAssist](references/settings-reference.md)

**カスタムPINコードを使用してください。**
- [BYOP カスタムPIN例](examples/byop-custom-pin.md)
- [JWT認証 - enable_byop](concepts/jwt-authentication.md)

**ハンドルページがリフレッシュ:**
- [自動接続例](examples/auto-reconnection.md)
- [セッションライフサイクル - 回復](concepts/session-lifecycle.md)

**npm と統合 (CDN ではなく):**
- [BYOP カスタムPIN例](examples/byop-custom-pin.md)
- [配布方法](concepts/distribution-methods.md)

**セッション接続の問題のデバッグ:**
- [よくある問題](troubleshooting/common-issues.md)
- [エラーコード](troubleshooting/error-codes.md)
- [セッションイベント - session_error](examples/session-events.md)

**CORS と CSP ヘッダーの設定:**
- [CORSとCSPガイド](troubleshooting/cors-csp.md)
- [ブラウザの互換性](troubleshooting/browser-compatibility.md)

## エラーコードによる

エラーコードソリューションのクイックルックアップ:

### セッションエラー
- **1001** (SESSION_START_FAILED) → [エラーコード](troubleshooting/error-codes.md)
- **1002** (SESSION_CONNECTING_IN_PROGRESS) → [エラーコード](troubleshooting/error-codes.md)
- **1004** (SESSION_COUNT_LIMIT) → [エラーコード](troubleshooting/error-codes.md)
- **1011** (SESSION_JOIN_FAILED) → [エラーコード](troubleshooting/error-codes.md)
- **1012** (SESSION_CUSTOMER_COUNT_LIMIT) → [エラーコード](troubleshooting/error-codes.md)
- **1013** (SESSION_AGENT_COUNT_LIMIT) → [エラーコード](troubleshooting/error-codes.md)
- **1015** (SESSION_DUPLICATE_USER) → [エラーコード](troubleshooting/error-codes.md)
- **1016** (NETWORK_ERROR) → [エラーコード](troubleshooting/error-codes.md)
- **1017** (SESSION_CANCELING_IN_PROGRESS) → [エラーコード](troubleshooting/error-codes.md)

### PIN エラー
- **1006** (SESSION_JOIN_PIN_NOT_FOUND) → [エラーコード](troubleshooting/error-codes.md)
- **1008** (SESSION_PIN_INVALID_FORMAT) → [エラーコード](troubleshooting/error-codes.md)
- **1009** (SESSION_START_PIN_REQUIRED) → [エラーコード](troubleshooting/error-codes.md)
- **1010** (SESSION_START_PIN_CONFLICT) → [エラーコード](troubleshooting/error-codes.md)

### Auth エラー
- **2001** (TOKEN_INVALID) → [エラーコード](troubleshooting/error-codes.md)

### サービスエラー
- **9999** (UNDEFINED) → [エラーコード](troubleshooting/error-codes.md)

## オフィシャル・リソース

外部の文書とサンプル:

- **公式ドキュメント**: https://developers.zoom.us/docs/cobrowse-sdk/
- **API リファレンス**: https://marketplacefront.zoom.us/sdk/cobrowse/
- **クイックスタートレポ**: https://github.com/zoom/CobrowseSDK-Quickstart
- **Authエンドポイント サンプル**: https://github.com/zoom/cobrowsesdk-auth-endpoint-sample
- **フォーラム**: https://devforum.zoom.us/
- **開発者ブログ**: https://developers.zoom.us/blog/?category=zoom-cobrowse-sdk

## ドキュメント構造

``````text
cobrowse-sdk/
├──SKILL.md # 主力エントリーポイント
├──SKILL.md # このファイル - 完全なナビゲーション
├── get-started.md # Step-by-step セットアップガイド
│
├──コンセプト/ # コアコンセプト
│ ├──2本ロールスプーン。md
│ ├──セッション・ライフサイクル・md
│ ├── jwt-authentication.md
│ └──配布方法
│
├──例/ # 作業事例
│ ├── 顧客統合
│ ├──エージェント・インテグレーション
│ ├── アノテーション
│ ├── プライバシー・マスキング
│ ├──リモート・アシスト
│ ├──マルチタブパーシステンス.md
│ ├── byop-custom-pin.md
│ ├──セッション・アヴェンツ
│ └──自動再接続.md
│
├──参照/ # API と config リファレンス
│ ├── api-reference.md # SDK メソッド
│ ├── 設定-reference.md # Init の設定
│ ├──セッション-events.md # イベントタイプ
│ ├── error-codes.md # エラー参照
│ ├── get-started.md # 公式ドキュメント(クローリング)
│ ├──の特徴.md # 公式ドキュメント(クローリング)
│ ├── 認可.md # 公式ドキュメント(クローリング)
│ └── api.md # API ドキュメント(クローリング)
│
└──トラブルシューティング/ # 問題解決
    ├── 共通点
    ├──エラーコード.md
    ├── コルス・クスペックス
    └──ブラウザ対応
``````

## ヒントを検索

**キーワードで探す:**
- 「注釈」 → [注釈ツール](examples/annotations.md)
- 「マスク」または「プライバシー」→[プライバシーのマスキング](examples/privacy-masking.md)
- "PIN" または "カスタム PIN" → [BYOPカスタムPIN](examples/byop-custom-pin.md)
- 「JWT」または「トークン」→[JWT認証](concepts/jwt-authentication.md)
- エラー → [エラーコード](troubleshooting/error-codes.md)
- 〈CORS〉または「CSP」→[コールスとCSP](troubleshooting/cors-csp.md)
- 「iframe」 → [エージェントの統合](examples/agent-integration.md)
- "npm" → [配布方法](concepts/distribution-methods.md) , [BYOP](examples/byop-custom-pin.md)
- "refresh" または "reconnect" → [自動再接続](examples/auto-reconnection.md)
- エージェント → [エージェントの統合](examples/agent-integration.md) , [2つのロールパターン](concepts/two-roles-pattern.md)
- "顧客" → [顧客統合](examples/customer-integration.md) , [2つのロールパターン](concepts/two-roles-pattern.md)

---

**必要なことを見つけないですか?** [公式ドキュメント](https://developers.zoom.us/docs/cobrowse-sdk/) をチェックするか、[フォーラム](https://devforum.zoom.us/) に尋ねます。

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-cobrowse-sdk
description: "Reference skill for Zoom Cobrowse SDK. Use after routing to a collaborative-support workflow when implementing browser co-browsing, annotation tools, privacy masking, remote assist, or PIN-based session sharing."
user-invocable: false
triggers:
  - "cobrowse"
  - "co-browse"
  - "collaborative browsing"
  - "agent assist"
  - "customer support screen share"
  - "zoom cobrowse"
---

# Zoom Cobrowse SDK - Web Development

Background reference for collaborative browsing on the web with Zoom Cobrowse SDK. Use this after the support workflow is clear and you need implementation detail.

**Official Documentation**: https://developers.zoom.us/docs/cobrowse-sdk/  
**API Reference**: https://marketplacefront.zoom.us/sdk/cobrowse/  
**Quickstart Repository**: https://github.com/zoom/CobrowseSDK-Quickstart  
**Auth Endpoint Sample**: https://github.com/zoom/cobrowsesdk-auth-endpoint-sample

## Quick Links

**New to Cobrowse SDK? Follow this path:**

1. **[Get Started Guide](get-started.md)** - Complete setup from credentials to first session
2. **[Session Lifecycle](concepts/session-lifecycle.md)** - Understanding customer and agent flows
3. **[JWT Authentication](concepts/jwt-authentication.md)** - Token generation and security
4. **[Customer Integration](examples/customer-integration.md)** - Integrate SDK into your website
5. **[Agent Integration](examples/agent-integration.md)** - Set up agent portal (iframe or npm)

**Core Concepts:**
- **[Two Roles Pattern](concepts/two-roles-pattern.md)** - Customer vs Agent architecture
- **[Session Lifecycle](concepts/session-lifecycle.md)** - PIN generation, connection, reconnection
- **[JWT Authentication](concepts/jwt-authentication.md)** - SDK Key vs API Key, role_type, claims
- **[Distribution Methods](concepts/distribution-methods.md)** - CDN vs npm (BYOP)

**Features:**
- **[Annotation Tools](examples/annotations.md)** - Drawing, highlighting, pointer tools
- **[Privacy Masking](examples/privacy-masking.md)** - Hide sensitive fields from agents
- **[Remote Assist](examples/remote-assist.md)** - Agent can scroll customer's page
- **[Multi-Tab Persistence](examples/multi-tab-persistence.md)** - Session continues across tabs
- **[BYOP Mode](examples/byop-custom-pin.md)** - Bring Your Own PIN with npm integration

**Troubleshooting:**
- **[Common Issues](troubleshooting/common-issues.md)** - Quick diagnostics and solutions
- **[Error Codes](troubleshooting/error-codes.md)** - Complete error reference
- **[CORS and CSP](troubleshooting/cors-csp.md)** - Cross-origin and security policy configuration
- **[Browser Compatibility](troubleshooting/browser-compatibility.md)** - Supported browsers and limitations
- **[5-Minute Runbook](RUNBOOK.md)** - Fast preflight checks before deep debugging

**Reference:**
- **[API Reference](references/api-reference.md)** - Complete SDK methods and events
- **[Settings Reference](references/settings-reference.md)** - All initialization settings
- **Integrated Index** - see the section below in this file

## SDK Overview

The Zoom Cobrowse SDK is a JavaScript library that provides:

- **Real-Time Co-Browsing**: Agent sees customer's browser activity live
- **PIN-Based Sessions**: Secure 6-digit PIN for customer-to-agent connection
- **Annotation Tools**: Drawing, highlighting, vanishing pen, rectangle, color picker
- **Privacy Masking**: CSS selector-based masking of sensitive form fields
- **Remote Assist**: Agent can scroll customer's page (with consent)
- **Multi-Tab Persistence**: Session continues when customer opens new tabs
- **Auto-Reconnection**: Session recovers from page refresh (2-minute window)
- **Session Events**: Real-time events for session state changes
- **HTTPS Required**: Secure connections (HTTP only works on loopback/local development hosts)
- **No Plugins**: Pure JavaScript, no browser extensions needed

## Two Roles Architecture

Cobrowse has **two distinct roles**, each with different integration patterns:

| Role | role_type | Integration | JWT Required | Purpose |
|------|-----------|-------------|--------------|---------|
| **Customer** | 1 | Website integration (CDN or npm) | Yes | User who shares their browser session |
| **Agent** | 2 | Iframe (CDN) or npm (BYOP only) | Yes | Support staff who views/assists customer |

**Key Insight**: Customer and agent use **different integration methods** but the same JWT authentication pattern.

## Read This First (Critical)

For customer/agent demos, treat the PIN from customer SDK event `pincode_updated` as the only user-facing PIN.

- Show one clearly labeled value in UI (for example, **Support PIN**).
- Use that same PIN for agent join.
- Do not expose provisional/debug PINs from backend pre-start records to users.

If these rules are ignored, agent desk often fails with `Pincode is not found` / code `30308`.

### Typical Production Flow (Most Common)

This is the flow most teams implement first, and what users usually expect in demos:

1. **Customer starts session first** (`role_type=1`)
   - Backend creates/records session
   - Backend returns customer JWT
   - Customer SDK starts and receives a PIN
2. **Agent joins second** (`role_type=2`)
   - Agent enters customer PIN
   - Backend validates PIN and session state
   - Backend returns agent JWT
   - Agent opens Zoom-hosted desk iframe (or custom npm agent UI in BYOP)

If a demo only has one generic "session" user, it is incomplete for real cobrowse operations.

## Prerequisites

### Platform Requirements

- **Supported Browsers**:
  - Chrome 80+ ✓
  - Firefox 78+ ✓
  - Safari 14+ ✓
  - Edge 80+ ✓
  - Internet Explorer ✗ (not supported)

- **Network Requirements**:
  - HTTPS required (HTTP works on loopback/local development hosts only)
  - Allow cross-origin requests to `*.zoom.us`
  - CSP headers must allow Zoom domains (see [CORS and CSP guide](troubleshooting/cors-csp.md))

- **Third-Party Cookies**:
  - Must enable third-party cookies for refresh reconnection
  - Privacy mode may limit certain features

### Zoom Account Requirements

1. **Zoom Workplace Account** with SDK Universal Credit
2. **Video SDK App** created in Zoom Marketplace
3. **Cobrowse SDK Credentials** from the app's Cobrowse tab

**Note**: Cobrowse SDK is a **feature of Video SDK** (not a separate product).

### Credentials Overview

You'll receive **4 credentials** from Zoom Marketplace → Video SDK App → Cobrowse tab:

| Credential | Type | Used For | Exposure Safe? |
|------------|------|----------|----------------|
| **SDK Key** | Public | CDN URL, JWT `app_key` claim | ✓ Yes (client-side) |
| **SDK Secret** | Private | Sign JWTs | ✗ No (server-side only) |
| **API Key** | Private | REST API calls (optional) | ✗ No (server-side only) |
| **API Secret** | Private | REST API calls (optional) | ✗ No (server-side only) |

**Critical**: SDK Key is **public** (embedded in CDN URL), but SDK Secret must **never** be exposed client-side.

## Quick Start

### Step 1: Get SDK Credentials

1. Go to [Zoom Marketplace](https://marketplace.zoom.us/)
2. Open your **Video SDK App** (or create one)
3. Navigate to the **Cobrowse** tab
4. Copy your credentials:
   - SDK Key
   - SDK Secret
   - API Key (optional)
   - API Secret (optional)

### Step 2: Set Up Token Server

Deploy a server-side endpoint to generate JWTs. Use the official sample:

```bash
git clone https://github.com/zoom/cobrowsesdk-auth-endpoint-sample.git
cd cobrowsesdk-auth-endpoint-sample
npm install

# Create .env file
cat > .env << EOF
ZOOM_SDK_KEY=your_sdk_key_here
ZOOM_SDK_SECRET=your_sdk_secret_here
PORT=4000
EOF

npm start
```

**Token endpoint:**
```javascript
// POST https://YOUR_TOKEN_SERVICE_BASE_URL
{
  "role": 1,           // 1 = customer, 2 = agent
  "userId": "user123",
  "userName": "John Doe"
}

// Response
{
  "token": "eyJhbGciOiJIUzI1NiIs..."
}
```

### Step 3: Customer Side Integration (CDN)

```html
<!DOCTYPE html>
<html>
<head>
  <title>Customer - Cobrowse Demo</title>
  <script type="module">
    const ZOOM_SDK_KEY = 'YOUR_SDK_KEY';
    
    // Load SDK from CDN
    (function(r, a, b, f, c, d) {
      r[f] = r[f] || { init: function() { r.ZoomCobrowseSDKInitArgs = arguments }};
      var fragment = a.createDocumentFragment();
      function loadJs(url) {
        c = a.createElement(b);
        d = a.getElementsByTagName(b)[0];
        c["async"] = false;
        c.src = url;
        fragment.appendChild(c);
      }
      loadJs(`https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js/2.13.2`);
      d.parentNode.insertBefore(fragment, d);
    })(window, document, "script", "ZoomCobrowseSDK");
  </script>
</head>
<body>
  <h1>Customer Support</h1>
  <button id="cobrowse-btn" disabled>Loading...</button>
  
  <!-- Sensitive fields - will be masked from agent -->
  <label>SSN: <input type="text" class="pii-mask" placeholder="XXX-XX-XXXX"></label>
  <label>Credit Card: <input type="text" class="pii-mask" placeholder="XXXX-XXXX-XXXX-XXXX"></label>
  
  <script type="module">
    let sessionRef = null;
    
    const settings = {
      allowAgentAnnotation: true,
      allowCustomerAnnotation: true,
      piiMask: {
        maskCssSelectors: ".pii-mask",
        maskType: "custom_input"
      }
    };
    
    ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
      if (success) {
        sessionRef = session;
        
        // Listen for PIN code
        session.on("pincode_updated", (payload) => {
          console.log("PIN Code:", payload.pincode);
          // IMPORTANT: this is the PIN agent should use
          alert(`Share this PIN with agent: ${payload.pincode}`);
        });
        
        // Listen for session events
        session.on("session_started", () => console.log("Session started"));
        session.on("agent_joined", () => console.log("Agent joined"));
        session.on("agent_left", () => console.log("Agent left"));
        session.on("session_ended", () => console.log("Session ended"));
        
        document.getElementById("cobrowse-btn").disabled = false;
        document.getElementById("cobrowse-btn").innerText = "Start Cobrowse Session";
      } else {
        console.error("SDK init failed:", error);
      }
    });
    
    document.getElementById("cobrowse-btn").addEventListener("click", async () => {
      // Fetch JWT from your server
      const response = await fetch("https://YOUR_TOKEN_SERVICE_BASE_URL", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 1,
          userId: "customer_" + Date.now(),
          userName: "Customer"
        })
      });
      const { token } = await response.json();
      
      // Start cobrowse session
      sessionRef.start({ sdkToken: token });
    });
  </script>
</body>
</html>
```

### Step 4: Agent Side Integration (Iframe)

```html
<!DOCTYPE html>
<html>
<head>
  <title>Agent Portal</title>
</head>
<body>
  <h1>Agent Portal</h1>
  <iframe 
    id="agent-iframe"
    width="1024" 
    height="768"
    allow="autoplay *; camera *; microphone *; display-capture *; geolocation *;"
  ></iframe>
  
  <script>
    async function connectAgent() {
      // Fetch JWT from your server
      const response = await fetch("https://YOUR_TOKEN_SERVICE_BASE_URL", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          role: 2,
          userId: "agent_" + Date.now(),
          userName: "Support Agent"
        })
      });
      const { token } = await response.json();
      
      // Load Zoom agent portal
      const iframe = document.getElementById("agent-iframe");
      iframe.src = `https://us01-zcb.zoom.us/sdkapi/zcb/frame-templates/desk?access_token=${token}`;
    }
    
    connectAgent();
  </script>
</body>
</html>
```

### Step 5: Test the Integration

1. Open **two separate browsers** (or incognito + normal)
2. **Customer browser**: Open customer page, click "Start Cobrowse Session"
3. **Customer browser**: Note the 6-digit PIN displayed
4. **Agent browser**: Open agent page, enter the PIN code
5. **Both browsers**: Session connects, agent can see customer's page
6. **Test features**: Annotations, data masking, remote assist

## Key Features

### 1. Annotation Tools

Both customer and agent can draw on the shared screen:

```javascript
const settings = {
  allowAgentAnnotation: true,      // Agent can draw
  allowCustomerAnnotation: true    // Customer can draw
};
```

**Available tools**:
- Pen (persistent)
- Vanishing pen (disappears after 4 seconds)
- Rectangle
- Color picker
- Eraser
- Undo/Redo

### 2. Privacy Masking

Hide sensitive fields from agents using CSS selectors:

```javascript
const settings = {
  piiMask: {
    maskType: "custom_input",           // Mask specific fields
    maskCssSelectors: ".pii-mask, #ssn", // CSS selectors
    maskHTMLAttributes: "data-sensitive=true" // HTML attributes
  }
};
```

**Supported masking**:
- Text nodes ✓
- Form inputs ✓
- Select elements ✓
- Images ✗ (not supported)
- Links ✗ (not supported)

### 3. Remote Assist

Agent can scroll the customer's page:

```javascript
const settings = {
  remoteAssist: {
    enable: true,
    enableCustomerConsent: true,        // Customer must approve
    remoteAssistTypes: ['scroll_page'], // Only scroll supported
    requireStopConfirmation: false      // Confirmation when stopping
  }
};
```

### 4. Multi-Tab Session Persistence

Session continues when customer opens new tabs:

```javascript
const settings = {
  multiTabSessionPersistence: {
    enable: true,
    stateCookieKey: '$$ZCB_SESSION$$'  // Cookie key (base64 encoded)
  }
};
```

## Session Lifecycle

### Customer Flow

1. **Load SDK** → CDN script loads `ZoomCobrowseSDK`
2. **Initialize** → `ZoomCobrowseSDK.init(settings, callback)`
3. **Fetch JWT** → Request token from your server (role_type=1)
4. **Start Session** → `session.start({ sdkToken })`
5. **PIN Generated** → `pincode_updated` event fires
6. **Share PIN** → Customer gives 6-digit PIN to agent
7. **Agent Joins** → `agent_joined` event fires
8. **Session Active** → Real-time synchronization begins
9. **End Session** → `session.end()` or agent leaves

### Agent Flow

1. **Fetch JWT** → Request token from your server (role_type=2)
2. **Load Iframe** → Point to Zoom agent portal with token
3. **Enter PIN** → Agent inputs customer's 6-digit PIN
4. **Connect** → `session_joined` event fires
5. **View Session** → Agent sees customer's browser
6. **Use Tools** → Annotations, remote assist, zoom
7. **Leave Session** → Click "Leave Cobrowse" button

### Session Recovery (Auto-Reconnect)

When customer refreshes the page:

```javascript
ZoomCobrowseSDK.init(settings, function({ success, session, error }) {
  if (success) {
    const sessionInfo = session.getSessionInfo();
    
    // Check if session is recoverable
    if (sessionInfo.sessionStatus === 'session_recoverable') {
      session.join();  // Auto-rejoin previous session
    } else {
      // Start new session
      session.start({ sdkToken });
    }
  }
});
```

**Recovery window**: 2 minutes. After 2 minutes, session ends.

## Critical Gotchas and Best Practices

### ⚠️ CRITICAL: SDK Secret Must Stay Server-Side

**Problem**: Developers often accidentally embed SDK Secret in frontend code.

**Solution**:
- ✓ **SDK Key** → Safe to expose (embedded in CDN URL)
- ✗ **SDK Secret** → Never expose (use for JWT signing server-side)

```javascript
// ❌ WRONG - Secret exposed in frontend
const jwt = signJWT(payload, 'YOUR_SDK_SECRET');  // Security risk!

// ✅ CORRECT - Secret stays on server
const response = await fetch('/api/token', {
  method: 'POST',
  body: JSON.stringify({ role: 1, userId, userName })
});
const { token } = await response.json();
```

### SDK Key vs API Key (Different Purposes!)

| Credential | Used For | JWT Claim |
|------------|----------|-----------|
| **SDK Key** | CDN URL, JWT `app_key` | `app_key: "SDK_KEY"` |
| **API Key** | REST API calls (optional) | Not used in JWT |

**Common mistake**: Using API Key instead of SDK Key in JWT `app_key` claim.

### Session Limits

| Limit | Value | What Happens |
|-------|-------|--------------|
| Customers per session | 1 | Error 1012: `SESSION_CUSTOMER_COUNT_LIMIT` |
| Agents per session | 5 | Error 1013: `SESSION_AGENT_COUNT_LIMIT` |
| Active sessions per browser | 1 | Error 1004: `SESSION_COUNT_LIMIT` |
| PIN code length | 10 chars max | Error 1008: `SESSION_PIN_INVALID_FORMAT` |

### Session Timeout Behavior

| Event | Timeout | What Happens |
|-------|---------|--------------|
| Agent waiting for customer | 3 minutes | Session ends automatically |
| Page refresh reconnection | 2 minutes | Session ends if not reconnected |
| Reconnection attempts | 2 times max | Session ends after 2 failed attempts |

### HTTPS Requirement

**Problem**: SDK doesn't load on HTTP sites.

**Solution**:
- Production: Use HTTPS ✓
- Development: Use a loopback host for local HTTP testing ✓
- Development: Use a local HTTPS endpoint with a trusted/self-signed cert if required ✓

### Third-Party Cookies Required

**Problem**: Refresh reconnection doesn't work.

**Solution**: Enable third-party cookies in browser settings.

**Affected scenarios**:
- Browser privacy mode
- Safari with "Prevent cross-site tracking" enabled
- Chrome with "Block third-party cookies" enabled

### Distribution Method Confusion

| Method | Use Case | Agent Integration | BYOP Required |
|--------|----------|-------------------|---------------|
| **CDN** | Most use cases | Zoom-hosted iframe | No (auto PIN) |
| **npm** | Custom agent UI, full control | Custom npm integration | Yes (required) |

**Key Insight**: If you want **npm** integration, you **must** use BYOP (Bring Your Own PIN) mode.

### Cross-Origin Iframe Handling

**Problem**: Cobrowse doesn't work in cross-origin iframes.

**Solution**: Inject SDK snippet into cross-origin iframes:

```html
<script>
const ZOOM_SDK_KEY = "YOUR_SDK_KEY_HERE";

(function(r,a,b,f,c,d){r[f]=r[f]||{init:function(){r.ZoomCobrowseSDKInitArgs=arguments}};
var fragment=a.createDocumentFragment();function loadJs(url) {c=a.createElement(b);d=a.getElementsByTagName(b)[0];c.async=false;c.src=url;fragment.appendChild(c);};
loadJs('https://us01-zcb.zoom.us/static/resource/sdk/${ZOOM_SDK_KEY}/js');d.parentNode.insertBefore(fragment,d);})(window,document,'script','ZoomCobrowseSDK');
</script>
```

**Same-origin iframes**: No extra setup needed.

## Known Limitations

### Synchronization Limits

**Not synchronized**:
- HTML5 Canvas elements
- WebGL content
- Audio and Video elements
- Shadow DOM
- PDF rendered with Canvas
- Web Components

**Partially synchronized**:
- Drop-down boxes (only selected result)
- Date pickers (only selected result)
- Color pickers (only selected result)

### Rendering Limits

- High-resolution images may be compressed
- Different screen sizes may cause CSS media query differences
- Cross-origin images may not render (CORS restrictions)
- Cross-origin fonts may not render (CORS restrictions)

### Masking Limits

**Supported**:
- Text nodes ✓
- Form inputs ✓
- Select elements ✓

**Not supported**:
- `<img>` elements ✗
- Links ✗

## Complete Documentation Library

This skill includes comprehensive guides organized by category:

### Core Concepts
- **[Two Roles Pattern](concepts/two-roles-pattern.md)** - Customer vs Agent architecture
- **[Session Lifecycle](concepts/session-lifecycle.md)** - Complete flow from start to end
- **[JWT Authentication](concepts/jwt-authentication.md)** - Token structure and signing
- **[Distribution Methods](concepts/distribution-methods.md)** - CDN vs npm (BYOP)

### Examples
- **[Customer Integration](examples/customer-integration.md)** - Complete customer-side setup
- **[Agent Integration](examples/agent-integration.md)** - Iframe and npm agent setups
- **[Annotations](examples/annotations.md)** - Drawing tools configuration
- **[Privacy Masking](examples/privacy-masking.md)** - Field masking patterns
- **[Remote Assist](examples/remote-assist.md)** - Agent page control
- **[Multi-Tab Persistence](examples/multi-tab-persistence.md)** - Cross-tab sessions
- **[BYOP Custom PIN](examples/byop-custom-pin.md)** - Custom PIN codes

### References
- **[API Reference](references/api-reference.md)** - Complete SDK methods and events
- **[Settings Reference](references/settings-reference.md)** - All initialization settings
- **[Error Codes](references/error-codes.md)** - Complete error reference
- **[Session Events](references/session-events.md)** - All event types

### Troubleshooting
- **[Common Issues](troubleshooting/common-issues.md)** - Quick diagnostics
- **[Error Codes](troubleshooting/error-codes.md)** - Error code reference
- **[CORS and CSP](troubleshooting/cors-csp.md)** - Cross-origin configuration
- **[Browser Compatibility](troubleshooting/browser-compatibility.md)** - Browser support

## Resources

- **Official Docs**: https://developers.zoom.us/docs/cobrowse-sdk/
- **API Reference**: https://marketplacefront.zoom.us/sdk/cobrowse/
- **Quickstart Repo**: https://github.com/zoom/CobrowseSDK-Quickstart
- **Auth Endpoint Sample**: https://github.com/zoom/cobrowsesdk-auth-endpoint-sample
- **Dev Forum**: https://devforum.zoom.us/
- **Developer Blog**: https://developers.zoom.us/blog/?category=zoom-cobrowse-sdk

---

**Need help?** Start with Integrated Index section below for complete navigation.

---

## Integrated Index

_This section was migrated from `SKILL.md`._

**Complete navigation guide for all Cobrowse SDK documentation.**

## Getting Started (Start Here!)

If you're new to Zoom Cobrowse SDK, follow this learning path:

1. **[SKILL.md](SKILL.md)** - Main overview and quick start
2. **[5-Minute Runbook](RUNBOOK.md)** - Preflight checks for common failures
3. **[Get Started Guide](get-started.md)** - Step-by-step setup from credentials to first session
4. **[Session Lifecycle](concepts/session-lifecycle.md)** - Understand the complete customer and agent flow
5. **[Customer Integration](examples/customer-integration.md)** - Integrate SDK into your website
6. **[Agent Integration](examples/agent-integration.md)** - Set up agent portal

## Core Concepts

Foundational concepts you need to understand:

- **[Two Roles Pattern](concepts/two-roles-pattern.md)** - Customer (role_type=1) vs Agent (role_type=2) architecture
- **[Session Lifecycle](concepts/session-lifecycle.md)** - Complete flow: init → start → PIN → connect → end
- **[JWT Authentication](concepts/jwt-authentication.md)** - Token structure, signing, SDK Key vs API Key
- **[Distribution Methods](concepts/distribution-methods.md)** - CDN vs npm (BYOP mode)

## Examples and Patterns

Complete working examples for common scenarios:

### Session Management
- **[Customer Integration](examples/customer-integration.md)** - Complete customer-side implementation (CDN and npm)
- **[Agent Integration](examples/agent-integration.md)** - Iframe and npm agent setup patterns
- **[Session Events](examples/session-events.md)** - Handle all session lifecycle events
- **[Auto-Reconnection](examples/auto-reconnection.md)** - Page refresh and session recovery

### Features
- **[Annotation Tools](examples/annotations.md)** - Enable drawing, highlighting, vanishing pen
- **[Privacy Masking](examples/privacy-masking.md)** - Mask sensitive fields with CSS selectors
- **[Remote Assist](examples/remote-assist.md)** - Agent can scroll customer's page
- **[Multi-Tab Persistence](examples/multi-tab-persistence.md)** - Session continues across browser tabs
- **[BYOP Custom PIN](examples/byop-custom-pin.md)** - Bring Your Own PIN with npm integration

## References

Complete API and configuration references:

### SDK Reference
- **[API Reference](references/api-reference.md)** - All SDK methods and interfaces
  - ZoomCobrowseSDK.init()
  - session.start()
  - session.join()
  - session.end()
  - session.on()
  - session.getSessionInfo()
  
- **[Settings Reference](references/settings-reference.md)** - All initialization settings
  - allowAgentAnnotation
  - allowCustomerAnnotation
  - piiMask
  - remoteAssist
  - multiTabSessionPersistence

- **[Session Events Reference](references/session-events.md)** - All event types
  - pincode_updated
  - session_started
  - session_ended
  - agent_joined
  - agent_left
  - session_error
  - session_reconnecting
  - remote_assist_started
  - remote_assist_stopped

### Error Reference
- **[Error Codes](references/error-codes.md)** - Complete error code reference
  - 1001-1017: Session errors
  - 2001: Token errors
  - 9999: Service errors

### Official Documentation
- **[Get Started](references/get-started.md)** - Official get started documentation (crawled)
- **[Features](references/features.md)** - Official features documentation (crawled)
- **[Authorization](references/authorization.md)** - Official JWT authorization docs (crawled)
- **[API Documentation](references/api.md)** - Crawled API reference docs

## Troubleshooting

Quick diagnostics and common issue resolution:

- **[Common Issues](troubleshooting/common-issues.md)** - Quick fixes for frequent problems
  - SDK not loading
  - Token generation fails
  - Agent can't connect
  - Fields not masked
  - Session doesn't reconnect after refresh

- **[Error Codes](troubleshooting/error-codes.md)** - Error code lookup and solutions
  - Session start/join failures (1001, 1011, 1016)
  - Session limit errors (1002, 1004, 1012, 1013, 1015)
  - PIN code errors (1006, 1008, 1009, 1010)
  - Token errors (2001)

- **[CORS and CSP](troubleshooting/cors-csp.md)** - Cross-origin and Content Security Policy setup
  - Access-Control-Allow-Origin headers
  - Content-Security-Policy headers
  - Cross-origin iframe handling
  - Same-origin iframe handling

- **[Browser Compatibility](troubleshooting/browser-compatibility.md)** - Browser requirements and limitations
  - Supported browsers (Chrome 80+, Firefox 78+, Safari 14+, Edge 80+)
  - Internet Explorer not supported
  - Privacy mode limitations
  - Third-party cookie requirements

## By Use Case

Find documentation by what you're trying to do:

### I want to...

**Set up cobrowse for the first time:**
- [Get Started Guide](get-started.md)
- [JWT Authentication](concepts/jwt-authentication.md)
- [Customer Integration](examples/customer-integration.md)
- [Agent Integration](examples/agent-integration.md)

**Add annotation tools:**
- [Annotation Tools Example](examples/annotations.md)
- [Settings Reference - allowAgentAnnotation](references/settings-reference.md#allowa gentannotation)
- [Settings Reference - allowCustomerAnnotation](references/settings-reference.md#allowcustomerannotation)

**Hide sensitive data from agents:**
- [Privacy Masking Example](examples/privacy-masking.md)
- [Settings Reference - piiMask](references/settings-reference.md#piimask)

**Let agents control customer's page:**
- [Remote Assist Example](examples/remote-assist.md)
- [Settings Reference - remoteAssist](references/settings-reference.md#remoteassist)

**Use custom PIN codes:**
- [BYOP Custom PIN Example](examples/byop-custom-pin.md)
- [JWT Authentication - enable_byop](concepts/jwt-authentication.md#enable-byop)

**Handle page refreshes:**
- [Auto-Reconnection Example](examples/auto-reconnection.md)
- [Session Lifecycle - Recovery](concepts/session-lifecycle.md#session-recovery)

**Integrate with npm (not CDN):**
- [BYOP Custom PIN Example](examples/byop-custom-pin.md)
- [Distribution Methods](concepts/distribution-methods.md#npm-integration)

**Debug session connection issues:**
- [Common Issues](troubleshooting/common-issues.md)
- [Error Codes](troubleshooting/error-codes.md)
- [Session Events - session_error](examples/session-events.md#session-error)

**Configure CORS and CSP headers:**
- [CORS and CSP Guide](troubleshooting/cors-csp.md)
- [Browser Compatibility](troubleshooting/browser-compatibility.md)

## By Error Code

Quick lookup for error code solutions:

### Session Errors
- **1001** (SESSION_START_FAILED) → [Error Codes](troubleshooting/error-codes.md#1001-session-start-failed)
- **1002** (SESSION_CONNECTING_IN_PROGRESS) → [Error Codes](troubleshooting/error-codes.md#1002-session-connecting-in-progress)
- **1004** (SESSION_COUNT_LIMIT) → [Error Codes](troubleshooting/error-codes.md#1004-session-count-limit)
- **1011** (SESSION_JOIN_FAILED) → [Error Codes](troubleshooting/error-codes.md#1011-session-join-failed)
- **1012** (SESSION_CUSTOMER_COUNT_LIMIT) → [Error Codes](troubleshooting/error-codes.md#1012-session-customer-count-limit)
- **1013** (SESSION_AGENT_COUNT_LIMIT) → [Error Codes](troubleshooting/error-codes.md#1013-session-agent-count-limit)
- **1015** (SESSION_DUPLICATE_USER) → [Error Codes](troubleshooting/error-codes.md#1015-session-duplicate-user)
- **1016** (NETWORK_ERROR) → [Error Codes](troubleshooting/error-codes.md#1016-network-error)
- **1017** (SESSION_CANCELING_IN_PROGRESS) → [Error Codes](troubleshooting/error-codes.md#1017-session-canceling-in-progress)

### PIN Errors
- **1006** (SESSION_JOIN_PIN_NOT_FOUND) → [Error Codes](troubleshooting/error-codes.md#1006-session-join-pin-not-found)
- **1008** (SESSION_PIN_INVALID_FORMAT) → [Error Codes](troubleshooting/error-codes.md#1008-session-pin-invalid-format)
- **1009** (SESSION_START_PIN_REQUIRED) → [Error Codes](troubleshooting/error-codes.md#1009-session-start-pin-required)
- **1010** (SESSION_START_PIN_CONFLICT) → [Error Codes](troubleshooting/error-codes.md#1010-session-start-pin-conflict)

### Auth Errors
- **2001** (TOKEN_INVALID) → [Error Codes](troubleshooting/error-codes.md#2001-token-invalid)

### Service Errors
- **9999** (UNDEFINED) → [Error Codes](troubleshooting/error-codes.md#9999-undefined)

## Official Resources

External documentation and samples:

- **Official Docs**: https://developers.zoom.us/docs/cobrowse-sdk/
- **API Reference**: https://marketplacefront.zoom.us/sdk/cobrowse/
- **Quickstart Repo**: https://github.com/zoom/CobrowseSDK-Quickstart
- **Auth Endpoint Sample**: https://github.com/zoom/cobrowsesdk-auth-endpoint-sample
- **Dev Forum**: https://devforum.zoom.us/
- **Developer Blog**: https://developers.zoom.us/blog/?category=zoom-cobrowse-sdk

## Documentation Structure

```
cobrowse-sdk/
├── SKILL.md                    # Main skill entry point
├── SKILL.md                    # This file - complete navigation
├── get-started.md              # Step-by-step setup guide
│
├── concepts/                   # Core concepts
│   ├── two-roles-pattern.md
│   ├── session-lifecycle.md
│   ├── jwt-authentication.md
│   └── distribution-methods.md
│
├── examples/                   # Working examples
│   ├── customer-integration.md
│   ├── agent-integration.md
│   ├── annotations.md
│   ├── privacy-masking.md
│   ├── remote-assist.md
│   ├── multi-tab-persistence.md
│   ├── byop-custom-pin.md
│   ├── session-events.md
│   └── auto-reconnection.md
│
├── references/                 # API and config references
│   ├── api-reference.md        # SDK methods
│   ├── settings-reference.md   # Init settings
│   ├── session-events.md       # Event types
│   ├── error-codes.md          # Error reference
│   ├── get-started.md          # Official docs (crawled)
│   ├── features.md             # Official docs (crawled)
│   ├── authorization.md        # Official docs (crawled)
│   └── api.md                  # API docs (crawled)
│
└── troubleshooting/            # Problem resolution
    ├── common-issues.md
    ├── error-codes.md
    ├── cors-csp.md
    └── browser-compatibility.md
```

## Search Tips

**Find by keyword:**
- "annotation" → [Annotation Tools](examples/annotations.md)
- "mask" or "privacy" → [Privacy Masking](examples/privacy-masking.md)
- "PIN" or "custom PIN" → [BYOP Custom PIN](examples/byop-custom-pin.md)
- "JWT" or "token" → [JWT Authentication](concepts/jwt-authentication.md)
- "error" → [Error Codes](troubleshooting/error-codes.md)
- "CORS" or "CSP" → [CORS and CSP](troubleshooting/cors-csp.md)
- "iframe" → [Agent Integration](examples/agent-integration.md)
- "npm" → [Distribution Methods](concepts/distribution-methods.md), [BYOP](examples/byop-custom-pin.md)
- "refresh" or "reconnect" → [Auto-Reconnection](examples/auto-reconnection.md)
- "agent" → [Agent Integration](examples/agent-integration.md), [Two Roles Pattern](concepts/two-roles-pattern.md)
- "customer" → [Customer Integration](examples/customer-integration.md), [Two Roles Pattern](concepts/two-roles-pattern.md)

---

**Not finding what you need?** Check the [Official Documentation](https://developers.zoom.us/docs/cobrowse-sdk/) or ask on the [Dev Forum](https://devforum.zoom.us/).

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.
````

</details>
