# ZoomアプリSDK

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/SKILL.md`

## 定義情報

- 登録名　`zoom-apps-sdk`
- 用途　ZoomアプリSDKのリファレンススキル。Zoom会議、Webinars、メインクライアント、Zoom電話内で実行するWebアプリを作成するときに、クライアント内のアプリケーションワークフローにルーティングした後に使用します。
- 利用者による呼び出し　`false`
呼び出しの例
  - 「Zoomアプリ」
  - 「イン・ミーティングアプリ」
  - 「Zoom内アプリ」
  - 「Zoomクライアントアプリ」
  - 「レイヤーapi」
  - 「没入モード」
  - 「カメラモード」
  - 「コラボレートモード」
  - おすすめアプリ
  - 「in-client oauth」のコンセプト
  - 「Zoomメール」
  - 「ドメインの許可リスト」
  - 「ドメインホワイトリスト」
  - 「urlホワイトリスト」
  - 「ブランクパネル」
  - 「runningContext」の一覧
  - "zoomSdk" の使い方


# ZoomアプリSDK

Zoomクライアント内で実行されるWebアプリのバックグラウンドリファレンス。優先順位`choose-zoom-approach`は、最初にレイヤーAPI、コラベートモード、固有のOAuth、ランタイム制約のためにここにルートします。

# ZoomアプリSDK

Zoomクライアント内で実行するWebアプリの構築 - 会議、ウェビナー、メインクライアント、およびZoom電話。

**公式ドキュメント**: https://developers.zoom.us/docs/zoom-apps/
**SDK リファレンス**: https://appssdk.zoom.us/
**NPMパッケージ**: https://www.npmjs.com/package/@zoom/appssdk

## クイックリンク

**Zoomアプリに新しい? このパスに従ってください:**

1. [建築設計](concepts/architecture.md) - フロントエンド/バックエンドパターン、埋め込みブラウザ、ディープリンク
2. [最初の手順](examples/quick-start.md) - 完全な作業エクスプレス+SDKアプリ
3. [コンテキストを実行](concepts/running-contexts.md) - アプリが実行される場所(inMeeting、MainClientなど)
4. [Zoomアプリと会議SDK](concepts/meeting-sdk-vs-zoom-apps.md) - 混合アプリの型をストップ
4. [クライアント OAuth](examples/in-client-oauth.md) - PKCE によるシームレスな認可
5. [API リファレンス](references/apis.md) - 100+ SDK メソッド
6. **統合インデックス** - このファイルで下のセクションを参照してください。
7. [5分ランブック](RUNBOOK.md) - ディープデバッグ前のプリフライトチェック

**参照:**
- [API リファレンス](references/apis.md) - すべてのSDKメソッドをカテゴリ別に分類
- [イベントの参照](references/events.md) - すべてのSDKイベントリスナー
- [レイヤー API](references/layers-api.md) - 没入型およびカメラモードのレンダリング
- [OAuth リファレンス](references/oauth.md) - OAuth はZoomアプリのフロー
- [Zoomメール](references/zmail-sdk.md) - メールプラグインの統合

**問題がありますか?**
- アプリはZoom → チェック ドメイン許可リスト にインストールされません。
- SDK エラー → [よくある問題](troubleshooting/common-issues.md)
- ローカルのdevセットアップ → [デバッグガイド](troubleshooting/debugging.md)
- バージョンアップグレード → [移行ガイド](troubleshooting/migration.md)
- フォーラム・デベロップドのFAQ → [フォーラムトップの質問](troubleshooting/forum-top-questions.md)

**没入型体験をつくろう**
- [層の没入モード](examples/layers-immersive.md) - カスタムビデオレイアウト
- [カメラモード](examples/layers-camera.md) - バーチャルカメラオーバーレイ

> **OAuth のヘルプが必要ですか?** 認証フローの [zoom-oauth](../oauth/SKILL.ja.md) スキルを参照してください。

## SDK の概要

ZoomアプリSDK(Zoom Apps SDK) `@zoom/appssdk` )Zoomの埋め込みブラウザで実行されるWebアプリ用のJavaScript APIを提供しています。

- **コンテキスト API** - ミーティング、ユーザー、参加者情報の取得
- **会議のアクション** - アプリの共有、参加者の招待、URLを開く
- **認可** - PKCE で OAuth を入力 (ブラウザーリダイレクトなし)
- **レイヤー API** - 没入型ビデオレイアウトとカメラモードオーバーレイ
- **コラボレーションモード** - 参加者間で共有アプリの状態
- **アプリ通信** - アプリインスタンス間で渡るメッセージ(メインクライアント&lt;->ミーティング)
- **メディアコントロール** - 仮想背景、カメラリスト、録画制御
- **UI コントロール** - アプリ、通知、ポップアップを拡大
- **イベント情報** - 状態、参加者、共有などの会議に反応する

## 前提条件

- Zoomアプリは、 **「Zoomアプリ」** 種類として設定されています。 [マーケットプレイス](https://marketplace.zoom.us/)
- OAuth 認証 (クライアント ID + シークレット) とZoomアプリスコープ
- Webアプリケーション(Node.js + Express 推奨)
- **ドメインホワイトリスト** マーケットプレースドメインのallowlist
- ローカル開発のためのngrokまたはHTTPSトンネル
- Node.js 18+ (バックエンドサーバ用)

## 最初の手順

### オプションA:NPM(フレームワークに推奨)

``````text
npm install @zoom/appssdk
``````

``````text
import zoomSdk from '@zoom/appssdk';

async function init() {
  try {
    const configResponse = await zoomSdk.config({
      capabilities: [
        'shareApp',
        'getMeetingContext',
        'getUserContext',
        'openUrl'
      ],
      version: '0.16'
    });

    console.log('Running context:', configResponse.runningContext);
    // 'inMeeting' | 'inMainClient' | 'inWebinar' | 'inImmersive' | 'inMist. 'inM' | 'inMist. 'inM' | 'inM' | 'inMé...

    const context = await zoomSdk.getMeetingContext();
    console.log('Meeting ID:', context.meetingID);
  } catch (error) {
    console.error('Not running inside Zoom:', error.message);
    showDemoMode();
  }
}
``````

### Option B: CDN (Vanilla JS) - ライセンス

``````text
<script src="https://appssdk.zoom.us/sdk.js"></script>

<script>
// クリティカル: "let zoomSdk" を宣言しないでください。SDK は window.zoomSdk をグローバルに定義します。
// "let zoomSdk = ..." による原因: SyntaxError: 非構成可能グローバルプロパティの再宣言
let sdk = window.zoomSdk;  // 異なる変数名を使用する

async function init() {
  try {
    const configResponse = await sdk.config({
      capabilities: ['shareApp', 'getMeetingContext', 'getUserContext'],
      version: '0.16'
    });

    console.log('Running context:', configResponse.runningContext);
  } catch (error) {
    console.error('Not running inside Zoom:', error.message);
    showDemoMode();
  }
}

function showDemoMode() {
  document.body.innerHTML = '<h1>Preview Mode</h1><p>Open this app inside Zoom to use.</p>';
}

document.addEventListener('DOMContentLoaded', () => {
  init();
  setTimeout(() => { if (!sdk) showDemoMode(); }, 3000);
});
</script>
``````

## 重要な: グローバル変数コンプリット

CDNスクリプトは、グローバルで `window.zoomSdk` を定義します。 **それを宣言しないでください:**

``````text
// WRONG - Zoomの埋め込みブラウザでSyntaxErrorを引き起こします
let zoomSdk = null;
zoomSdk = window.zoomSdk;

// CORRECT - 異なる変数名を使用する
let sdk = window.zoomSdk;

// ALSO CORRECT - NPM インポート(競合なし)
import zoomSdk from '@zoom/appssdk';
``````

CDN のアプローチのみに適用されます。 NPM インポートはモジュールスコープ変数、競合しません。

## ブラウザプレビュー/デモモード

SDKはZoomクライアント内でのみ機能します。通常のブラウザでアクセスする場合:
- `window.zoomSdk` 存在しているが、 `sdk.config()` エラーを投げる
- 常にフォールバックUIでトライ/キャッシュを実装
- ケースSDKがハングする時にタイムアウト(3秒)を追加

## URL ホワイトリスト(必須)

**ドメインがホワイトリストされていない限り、アプリはZoomにロードされません。**

1. 行き方 [Zoomマーケットプレイス](https://marketplace.zoom.us/)
2. アプリを開く → **機能** タブ
3. で **Zoomアプリ** , 見つける **Add 許可リスト**
4. ドメインを追加(例:生産用 `yourdomain.com`、 `xxxxx.ngrok.io` dev)

これにより、Zoomクライアントはエラーメッセージなしで空白パネルを表示します。

## OAuthスコープ(必須)

機能には、市場において有効な OAuth スコープのマッチングが必要です。

| 機能の能力 | 必須範囲 |
|------------|----------------|
| `getMeetingContext` | `zoomapp:inmeeting` |
| `getUserContext` | `zoomapp:inmeeting` |
| `shareApp` | `zoomapp:inmeeting` |
| `openUrl` | `zoomapp:inmeeting` |
| `sendAppInvitation` | `zoomapp:inmeeting` |
| `runRenderingContext` | `zoomapp:inmeeting` |
| `authorize` | `zoomapp:inmeeting` |
| `getMeetingParticipants` | `zoomapp:inmeeting` |

**スコープを追加するには:** マーケットプレイス -> アプリ -> **スコープ** タブ → 必要なスコープを追加します。

スコープ = 機能がサイレントに失敗したり、エラーをスローしたりする。新しいスコープを追加すれば、ユーザは再承認しなければなりません。

## コンテキストを実行

アプリはZoom内の異なる表面で実行されます。 `configResponse.runningContext` では、次の場所を説明します。

| 背景 | 表面を覆う | 説明 |
|---------|---------|-------------|
| `inMeeting` | 会議のサイドバー | ほとんどの共通。利用可能な完全なミーティングAPI |
| `inMainClient` | 主要な顧客パネル | ホームタブ。 コンテキストAPIをミーティングしない |
| `inWebinar` | ウェビナーサイドバー | ホスト/パネリスト。ミーティング+ウェビナーAPI |
| `inImmersive` | レイヤー API | フルスクリーンのカスタムレンダリング |
| `inCamera` | カメラモード | バーチャルカメラオーバーレイ |
| `inCollaborate` | コラボレーションモード | 共有状態のコンテキスト |
| `inPhone` | Zoom電話 | 電話電話アプリ |
| `inChat` | チームチャット | チャットサイドバー |

コンテキスト固有の動作と API の [コンテキストを実行](concepts/running-contexts.md) を参照してください。

## SDK 初期化パターン

Zoomアプリが始まります `config()` :

``````text
import zoomSdk from '@zoom/appssdk';

const configResponse = await zoomSdk.config({
  capabilities: [
    // 使用するすべての API をリスト
    'getMeetingContext',
    'getUserContext',
    'shareApp',
    'openUrl',
    'authorize',
    'onAuthorized'
  ],
  version: '0.16'
});

// configResponse には以下が含まれます。
// {
//   runContext: 'inMeeting' の実行
//   クライアントバージョン: '5.x.x',
//   unsupportedApis: [] // このクライアントバージョンでサポートされていない API
// }
``````

**ルール:**
1. `config()` 他のSDKメソッドの前に呼び出される必要があります
2. リストされている機能だけ `config()` 利用できる
3. 能力は、市場におけるOAuthスコープに一致しなければなりません
4. 優雅な劣化のために `unsupportedApis` をチェック

## クライアント OAuth (Summary)

認可のための最高のUX - ブラウザリダイレクトなし:

``````text
// 1. バックエンドからコードチャレンジを取得する
const { codeChallenge, state } = await fetch('/api/auth/challenge').then(r => r.json());

// 2. トリガの固有の認証
await zoomSdk.authorize({ codeChallenge, state });

// 3. 承認結果のリスニング
zoomSdk.addEventListener('onAuthorized', async (event) => {
  const { code, state } = event;
  // 4. トークン交換のバックエンドにコードを送信
  await fetch('/api/auth/token', {
    method: 'POST',
    body: JSON.stringify({ code, state })
  });
});
``````

完全な実装については、 [クライアント OAuth ガイド](examples/in-client-oauth.md) を参照してください。

## レイヤー API (概要)

没入型ビデオレイアウトとカメラオーバーレイをビルドする:

``````text
// 没入モードを開始する - ギャラリービューを置き換える
await zoomSdk.runRenderingContext({ view: 'immersive' });

// 参加者のビデオフィードを位置
await zoomSdk.drawParticipant({
  participantUUID: 'user-uuid',
  x: 0, y: 0, width: 640, height: 480, zIndex: 1
});

// オーバーレイ画像を追加
await zoomSdk.drawImage({
  imageData: canvas.toDataURL(),
  x: 0, y: 0, width: 1280, height: 720, zIndex: 0
});

// 没入モードを出る
await zoomSdk.closeRenderingContext();
``````

参照してください [層の没入型](examples/layers-immersive.md) と [カメラモード](examples/layers-camera.md) .

## 環境変数

| 変数 | 説明 | どこからでも見つけられる |
|----------|-------------|---------------|
| `ZOOM_APP_CLIENT_ID` | App クライアント ID | マーケットプレイス -> アプリ -> アプリの認証 |
| `ZOOM_APP_CLIENT_SECRET` | Appクライアントシークレット | マーケットプレイス -> アプリ -> アプリの認証 |
| `ZOOM_APP_REDIRECT_URI` | OAuth リダイレクト URL | サーバ URL + `/auth` |
| `SESSION_SECRET` | Cookie 署名シークレット | ランダムな文字列を生成する |
| `ZOOM_HOST` | ZoomホストURL | `https://zoom.us` (または `https://zoomgov.com`) |

## 共通 API

| API | 説明 |
|-----|-------------|
| `config()` | SDK、リクエスト機能の初期化 |
| `getMeetingContext()` | ミーティングID、トピック、ステータスの取得 |
| `getUserContext()` | ユーザー名、ロール、参加者IDの取得 |
| `getRunningContext()` | 現在の実行コンテキストを取得する |
| `getMeetingParticipants()` | 参加者リスト |
| `shareApp()` | 参加者とアプリ画面を共有 |
| `openUrl({ url })` | 外部ブラウザでURLを開く |
| `sendAppInvitation()` | ユーザーがアプリを開くように招待する |
| `authorize()` | トリガー インクリエント OAuth |
| `connect()` | 他のアプリインスタンスに接続 |
| `postMessage()` | 接続されたインスタンスにメッセージを送信する |
| `runRenderingContext()` | レイヤー API (没入型/カメラ) の開始 |
| `expandApp({ action })` | 拡張/照光アプリパネル |
| `showNotification()` | Zoomインで通知を表示する |

## 完全なドキュメントライブラリ

### コアコンセプト
- [建築設計](concepts/architecture.md) - フロントエンド/バックエンドパターン、埋め込みブラウザ、ディープリンク、X-Zoom-App-Context
- [コンテキストを実行](concepts/running-contexts.md) - すべてのコンテキスト、コンテキスト固有の API 、マルチインスタンス通信
- [セキュリティ](concepts/security.md) - OWASPヘッダー、CSP、クッキーセキュリティ、PKCE、トークンストレージ

### 完全な例
- [最初の手順](examples/quick-start.md) - Hello World Express + SDK アプリ
- [クライアント OAuth](examples/in-client-oauth.md) - PKCE 認可フロー
- [層の没入型](examples/layers-immersive.md) - カスタムビデオレイアウト
- [カメラモード](examples/layers-camera.md) - バーチャルカメラオーバーレイ
- [コラボレーションモード](examples/collaborate-mode.md) - 参加者間で共有状態
- [ゲストモード](examples/guest-mode.md) - Unauthenticated/authenticated/authorized 状態
- [ブレイクアウトルーム](examples/breakout-rooms.md) - 部屋の検出およびクロスルームの状態
- [アプリ通信](examples/app-communication.md) - インスタンス間の+ postMessageを接続します

### 問題への対処
- [よくある問題](troubleshooting/common-issues.md) - クイック診断とエラーコード
- [デバッグ](troubleshooting/debugging.md) - ローカルのdev、ngrok、ブラウザのプレビュー
- [移行](troubleshooting/migration.md) - SDKバージョンアップノート

### 参考資料
- [API リファレンス](references/apis.md) - 100以上のSDKメソッド
- [イベントの参照](references/events.md) - すべてのSDKイベントリスナー
- [レイヤー API リファレンス](references/layers-api.md) - 描画とレンダリング方法
- [OAuth リファレンス](references/oauth.md) - OAuth はZoomアプリのフロー
- [Zoomメール](references/zmail-sdk.md) - メールプラグインの統合

## サンプルリポジトリ

### 公式(Zoom)

| リポジトリ | 種類 | 更新履歴 | 状態 | SDKバージョン |
|-----------|------|-------------|--------|-------------|
| [zoomapps-sample-js](https://github.com/zoom/zoomapps-sample-js) | ワールド(Vanilla JS) | 2025年12月20日 | アクティブ | ^0.16.26 |
| [zoomapps-advancedsample-react](https://github.com/zoom/zoomapps-advancedsample-react) | 上級(React + Redis) | 10月2025日 | アクティブ | 0.16.0 |
| [zoomapps-customlayout-js](https://github.com/zoom/zoomapps-customlayout-js) | レイヤー API | 2023年11月 | スタトル | ^0.16.8 |
| [zoomapps-texteditor-vuejs](https://github.com/zoom/zoomapps-texteditor-vuejs) | コラボレーション(Vue + Y.js) | 10月20日(火) | スタトル | ^0.16.7 |
| [zoomapps-serverless-vuejs](https://github.com/zoom/zoomapps-serverless-vuejs) | サーバレス(Firebase) | 2024年8月 | スタトル | ^0.16.21 |
| [zoomapps-cameramode-vuejs](https://github.com/zoom/zoomapps-cameramode-vuejs) | カメラモード | - | - | - |
| [zoomapps-workshop-sample](https://github.com/zoom/zoomapps-workshop-sample) | ワークショップ | - | - | - |

**新規プロジェクトにおすすめ:** ご使用の`@zoom/appssdk`バージョン`^0.16.26`。

### コミュニティ

| 種類 | リポジトリ | 説明 |
|------|------------|-------------|
| 図書館 | [harvard-edtech/zaccl](https://github.com/harvard-edtech/zaccl) | Zoomアプリ完全接続ライブラリ |

**完全なリスト** : 参照 [general/references/community-repos.md](../general/references/community-repos.md)

### 学習パス

1. **スタート** : `zoomapps-sample-js` - 最新, 最も最新
2. **アドバンスト** : `zoomapps-advancedsample-react` - 包括的な(OAuth、ゲストモード、コラベート)
3. **専門分野** : 機能に基づくピック(レイヤー、サーバーレス、カメラモード)

## 重要な Gotchas(開発から)

### 1. グローバル変数コンプリット
CDNスクリプトは`window.zoomSdk`を定義します。 `let zoomSdk`をコードが原因`SyntaxError: redeclaration of non-configurable global property`で宣言します。 `let sdk = window.zoomSdk`または[NPM]のインポートを使用します。

### 2. ドメイン・アキュリット
アプリのURL **必須 必須** マーケットプレースドメインのallowlistになります。それなしで、Zoomはエラーなしで空白パネルを表示します。また追加します `appssdk.zoom.us` 使用するCDNドメイン。

### 3. 能力はリストされている必要があります
`config({ capabilities: [...] })` にリストされている API のみが利用できます。未リストされた API を呼び出すとエラーが発生します。イベントリスナーにはこれも当てはまります。

### 4. SDKはZoomレンズの内でのみ動作します
`zoomSdk.config()` Zoomクライアントの外に投げます。ブラウザのフォールバックで常に試行/キャッシュをラップします。
``````text
try { await zoomSdk.config({...}); } catch { showBrowserPreview(); }
``````

### 5. ngrok URL の変更
再起動時にngrok URLが変更されます。マーケットプレースには4箇所のURL、リダイレクトURL、OAuth許可リスト、ドメイン許可リストを更新する必要があります。安定したサブドメインのngrok有料プランを検討してください。

### 6. クライアント OAuth と Web OAuth
最適なUX - ブラウザリダイレクトなしの`zoomSdk.authorize()`(In-Client)を使用します。 Marketplaceから初期インストール用のWebリダイレクトにのみフォールバックします。

### 7. カメラ モード CEF のレースの状態
カメラモードは初期化に時間がかかるCEFを使用します。 `drawImage`/ `drawWebView` は、呼び出しが早い場合は失敗する可能性があります。 応答性を要求して再試行を実行します。

### 8. クッキーの設定
Zoomレンズの埋め込みブラウザでは、クッキーを伴って使用する必要があります `SameSite=None` とりあえず `Secure=true` . これを使わずに、セッションは静かに中断します。

### 9. 国家の検証
常に OAuth `state` パラメータを検証して、CSRF 攻撃を防ぐことができます。暗号化されたランダムな状態を生成し、保存し、コールバックで確認します。

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/zoom-apps/
- **SDKリファレンス**: https://appssdk.zoom.us/
- **NPMパッケージ**: https://www.npmjs.com/package/@zoom/appssdk
- **開発者フォーラム**: https://devforum.zoom.us/
- **GitHub SDK ソース**: https://github.com/zoom/appssdk

---

**助けを必要として下さいか。** 統合インデックスセクションで、完全なナビゲーションが始まります。

---

## 統合インデックス

_このセクションは`SKILL.md`から移行されました。_

## クイックスタートパス

**Zoomアプリに新しい場合は、この注文に従ってください:**

1. **プレッションライトチェックを最初に実行する** -> [RUNBOOK.md](RUNBOOK.md)

2. **建築を読む** -> [concepts/architecture.md](concepts/architecture.md)
   - フロントエンド/バックエンドパターン、埋め込みブラウザ、ディープリンク
   - Zoomがアプリにどのようにロードして通信するかを理解する

3. **最初のアプリをビルドする** -> [examples/quick-start.md](examples/quick-start.md)
   - 完全なエクスプレス+ SDK Hello World
   - ローカル開発のためのngrokセットアップ

4. **実行中のコンテキストを理解する** -> [concepts/running-contexts.md](concepts/running-contexts.md)
   - アプリが実行される場所(ミーティング、メインクライアント、インウェビナーなど)
   - コンテキスト固有の API と制限

5. **OAuth の実装** -> [examples/in-client-oauth.md](examples/in-client-oauth.md)
   - PKCE でオリエント OAuth (ベスト UX)
   - トークン交換とストレージ

6. **機能を追加** -> [references/apis.md](references/apis.md)
   - カテゴリで編成された100以上のSDKメソッド
   - 各コード例

7. **トラブルシューティング** -> [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - 一般的な問題のための速い診断

---

## ドキュメント構造

``````text
zoom-apps-sdk/
├──SKILL.md # 主力の概要
├──SKILL.md # このファイル - ナビゲーションガイド
│
├──コンセプト/ # 建築のコアパターン
│ ├──アーキテクチャー。md # フロントエンド/バックエンド、埋め込みブラウザ、OAuthフロー
│ ├── 実行中のcontexts.md # アプリが実行する場所 + コンテキスト固有の API
│ └──セキュリティ.md # OWASP ヘッダ、CSP、データアクセスレイヤー
│
├──例/ # 完全な作業コード
│ ├── クイックスタート。md # Hello World - 最小限の Express + SDK アプリ
│ ├── クライアント・オース.md # PKCE でクライアント・オース
│ ├──レイヤー・イマーシブ.md #レイヤー API - 没入モード(カスタムレイアウト)
│ ├──レイヤーカメラ.md #レイヤーAPI - カメラモード(バーチャルカメラ)
│ ├──コラボレーションモード # コラボレートモード(共有状態)
│ ├── ゲストモード # ゲストモード(未認証→認定)
│ ├── ブレイクアウトルーム.md # ブレイクアウトルームの統合
│ └── アプリ通信.md # インスタンス間の+ postMessageを接続する
│
├──トラブルシューティング/ #問題解決ガイド
│ ├── 共通点.md # クイック診断、エラーコード
│ ├── debugging.md #ローカルのdevセットアップ、ngrok、ブラウザプレビュー
│ └── migration.md # SDK バージョンマイグレーションノート
│
└──参考文献/ # リファレンスドキュメント
    ├── apis.md # API リファレンス(100以上のメソッド)を完成させる
    ├──イベント.md # SDKイベント
    ├──層-api.md #レイヤーAPI 詳細な参照
    ├──oauth.md # OAuth がZoomアプリのフロー
    └──zmail-sdk.md #Zoomメールの統合
``````

---

## 使用事例

### 基本的なZoomアプリをビルドしたい
1. [建築設計](concepts/architecture.md) - パターンを理解する
2. [最初の手順](examples/quick-start.md) - ビルドハローワールド
3. [クライアント OAuth](examples/in-client-oauth.md) - 許可の追加
4. [セキュリティ](concepts/security.md) - 必須ヘッダー

### 没入型ビデオレイアウト(Layers API)
1. [層の没入型](examples/layers-immersive.md) - カスタムビデオの位置
2. [レイヤー API リファレンス](references/layers-api.md) - すべての描画方法
3. [アプリ通信](examples/app-communication.md) - 参加者のレイアウトを同期する

### バーチャルカメラのオーバーレイをしたい
1. [カメラモード](examples/layers-camera.md) - カメラモードレンダー
2. [レイヤー API リファレンス](references/layers-api.md) - 描画方法

### リアルタイムコラボレーションをしたい
1. [コラボレーションモード](examples/collaborate-mode.md) - 共有された状態の API
2. [アプリ通信](examples/app-communication.md) - インスタンスメッセージング

### ゲスト/匿名アクセスをしたい
1. [ゲストモード](examples/guest-mode.md) - 3つの承認状態
2. [クライアント OAuth](examples/in-client-oauth.md) - プロンプト認証フロー

### ブレイクアウトルームサポートをしたい
1. [ブレイクアウトルーム](examples/breakout-rooms.md) - 部屋の検出および状態のsync

### クライアントとミーティング間で同期したい
1. [アプリ通信](examples/app-communication.md) - 接続 + 投稿メッセージ
2. [コンテキストを実行](concepts/running-contexts.md) - 多国籍行動

### サーバレスな展開をしたい
1. [最初の手順](examples/quick-start.md) - ベースパターンを最初に理解
2. サンプル: [zoomapps-serverless-vuejs](https://github.com/zoom/zoomapps-serverless-vuejs) - 火基礎パターン

### Zoom Mailの統合を追加したい
1. [Zoomメール参照](references/zmail-sdk.md) - REST API +メールプラグイン

### エラーが出ている
1. [よくある問題](troubleshooting/common-issues.md) - クイック診断テーブル
2. [デバッグ](troubleshooting/debugging.md) - ローカルの開発者セットアップ、DevTools
3. [移行](troubleshooting/migration.md) - バージョンの互換性

---

## 重要な文書

### 1. 建築(財団)
[concepts/architecture.md](concepts/architecture.md)

Zoomアプリの動作方法を理解する:埋め込みブラウザでフロントエンド、OAuth/API、SDKをブリッジとしてバックエンドします。これなしでは、何も意味しません。

### 2. クイックスタート(ファーストアプリ)
[examples/quick-start.md](examples/quick-start.md)

完全な作業コード。 ダイビング前に実行されている何かを高度な機能に取得します。

### 3. 共通課題(MOSTコンモンプロブムス)
[troubleshooting/common-issues.md](troubleshooting/common-issues.md)

90%のZoom Appsの問題は、ドメイン・ウィットリスト、グローバル変数の競合、または欠落する機能です。

---

## 主要学習

### 重要な発見:

1. **グローバル変数コンプリートは#1 Gotchaです**
   - CDNスクリプトは、グローバルで `window.zoomSdk`を定義します。
   - `let zoomSdk = ...` は、Zoom のブラウザで SyntaxError を引き起こします。
   - ご使用の用途 `let sdk = window.zoomSdk` または NPM のインポート

2. **ドメイン許可リストは非交渉可能です**
   - ドメインがホワイトリストされていない場合、アプリはゼロエラーで空白パネルを表示します
   - ドメインを含まなければならない `appssdk.zoom.us` CDNドメインと任意のCDNドメイン
   - ngrok URL が再起動時に変更される - 毎回マーケットプレースを更新する必要があります

3. **config() すべてをゲート**
   - 最初に呼び出されるべき、すべての機能のリストをしなければなりません
   - 未リスト化の機能はエラーを投げます
   - クライアントバージョンの互換性をチェックする `unsupportedApis`

4. **UXのWeb OAuth - UXのWeb OAuth**
   - `authorize()` Zoom(ブラウザリダイレクトなし)でユーザをキープ
   - Web リダイレクトは初期のマーケットプレイスのインストールのみ
   - PKCE を常に実行します。 ( code_verifier + code_challenge )

5. **2つのアプリインスタンスは同時実行できます**
   - 主要なクライアントインスタンス + ミーティングインスタンス
   - それらの間で同期するために`connect()` + `postMessage()`を使用する
   - 主要クライアントの事前ミーティング設定、会議での使用

6. **カメラモードはCEFのクォーツを持っています**
   - CEF 初期化は時間がかかります
   - 呼び出しを描画しても、初期に失敗する可能性があります
   - 指数関数的なバックオフで再試行を使用する

7. **Cookieの設定 マット**
   - `SameSite=None` + `Secure=true` 必須
   - これにより、セッションは埋め込まれたブラウザで無事に失敗します

---

## 早見表

### 「ブランクパネルのアプリ表示」
-> [ドメイン許可リスト](troubleshooting/common-issues.md) - マーケットプレイスにドメインを追加する

### 「SyntaxError: 再宣言」
-> [グローバル変数](troubleshooting/common-issues.md) - 利用 `let sdk = window.zoomSdk`

### "config() はエラーをスローします"
-> [ブラウザプレビュー](troubleshooting/debugging.md) - Zoom内でのみSDKが動作

### 「APIコールは無声に失敗します」
-> [OAuthの権限範囲](troubleshooting/common-issues.md) - マーケットプレイスで必要なスコープを追加します。

### 「【成熟】を実装する方法」
-> [API リファレンス](references/apis.md) - 方法、必要なチェック機能を見つける

### 「ローカルでテストする方法」
-> [デバッグガイド](troubleshooting/debugging.md) - ngrok + マーケットプレースの設定

---

## ドキュメントバージョン

基本情報 **@zoom/appsdk v0.16.x の** (レート:0.16.26+)

---

**ハッピーコーディング!**

まずは [建築設計](concepts/architecture.md) パターンを理解するために、 [最初の手順](examples/quick-start.md) まずはアプリをビルドする

---

<details>
<summary>原文を開く</summary>

````text
---
name: zoom-apps-sdk
description: Reference skill for Zoom Apps SDK. Use after routing to an in-client app workflow when building web apps that run inside Zoom meetings, webinars, the main client, or Zoom Phone.
user-invocable: false
triggers:
  - "zoom app"
  - "in-meeting app"
  - "app inside zoom"
  - "zoom client app"
  - "layers api"
  - "immersive mode"
  - "camera mode"
  - "collaborate mode"
  - "appssdk"
  - "in-client oauth"
  - "zoom mail"
  - "domain allowlist"
  - "domain whitelist"
  - "url whitelisting"
  - "blank panel"
  - "runningContext"
  - "zoomSdk"
---

# Zoom Apps SDK

Background reference for web apps that run inside the Zoom client. Prefer `choose-zoom-approach` first, then route here for Layers API, Collaborate Mode, in-client OAuth, and runtime constraints.

# Zoom Apps SDK

Build web apps that run inside the Zoom client - meetings, webinars, main client, and Zoom Phone.

**Official Documentation**: https://developers.zoom.us/docs/zoom-apps/
**SDK Reference**: https://appssdk.zoom.us/
**NPM Package**: https://www.npmjs.com/package/@zoom/appssdk

## Quick Links

**New to Zoom Apps? Follow this path:**

1. **[Architecture](concepts/architecture.md)** - Frontend/backend pattern, embedded browser, deep linking
2. **[Quick Start](examples/quick-start.md)** - Complete working Express + SDK app
3. **[Running Contexts](concepts/running-contexts.md)** - Where your app runs (inMeeting, inMainClient, etc.)
4. **[Zoom Apps vs Meeting SDK](concepts/meeting-sdk-vs-zoom-apps.md)** - Stop mixing app types
4. **[In-Client OAuth](examples/in-client-oauth.md)** - Seamless authorization with PKCE
5. **[API Reference](references/apis.md)** - 100+ SDK methods
6. **Integrated Index** - see the section below in this file
7. **[5-Minute Runbook](RUNBOOK.md)** - Preflight checks before deep debugging

**Reference:**
- **[API Reference](references/apis.md)** - All SDK methods by category
- **[Events Reference](references/events.md)** - All SDK event listeners
- **[Layers API](references/layers-api.md)** - Immersive and camera mode rendering
- **[OAuth Reference](references/oauth.md)** - OAuth flows for Zoom Apps
- **[Zoom Mail](references/zmail-sdk.md)** - Mail plugin integration

**Having issues?**
- App won't load in Zoom → Check [Domain Allowlist](#url-whitelisting-required) below
- SDK errors → [Common Issues](troubleshooting/common-issues.md)
- Local dev setup → [Debugging Guide](troubleshooting/debugging.md)
- Version upgrade → [Migration Guide](troubleshooting/migration.md)
- Forum-derived FAQs → [Forum Top Questions](troubleshooting/forum-top-questions.md)

**Building immersive experiences?**
- [Layers Immersive Mode](examples/layers-immersive.md) - Custom video layouts
- [Camera Mode](examples/layers-camera.md) - Virtual camera overlays

> **Need help with OAuth?** See the **[zoom-oauth](../oauth/SKILL.md)** skill for authentication flows.

## SDK Overview

The Zoom Apps SDK (`@zoom/appssdk`) provides JavaScript APIs for web apps running in Zoom's embedded browser:

- **Context APIs** - Get meeting, user, and participant info
- **Meeting Actions** - Share app, invite participants, open URLs
- **Authorization** - In-Client OAuth with PKCE (no browser redirect)
- **Layers API** - Immersive video layouts and camera mode overlays
- **Collaborate Mode** - Shared app state across participants
- **App Communication** - Message passing between app instances (main client <-> meeting)
- **Media Controls** - Virtual backgrounds, camera listing, recording control
- **UI Controls** - Expand app, notifications, popout
- **Events** - React to meeting state, participants, sharing, and more

## Prerequisites

- Zoom app configured as **"Zoom App"** type in [Marketplace](https://marketplace.zoom.us/)
- OAuth credentials (Client ID + Secret) with Zoom Apps scopes
- Web application (Node.js + Express recommended)
- **Your domain whitelisted** in Marketplace domain allowlist
- ngrok or HTTPS tunnel for local development
- Node.js 18+ (for the backend server)

## Quick Start

### Option A: NPM (Recommended for frameworks)

```bash
npm install @zoom/appssdk
```

```javascript
import zoomSdk from '@zoom/appssdk';

async function init() {
  try {
    const configResponse = await zoomSdk.config({
      capabilities: [
        'shareApp',
        'getMeetingContext',
        'getUserContext',
        'openUrl'
      ],
      version: '0.16'
    });

    console.log('Running context:', configResponse.runningContext);
    // 'inMeeting' | 'inMainClient' | 'inWebinar' | 'inImmersive' | ...

    const context = await zoomSdk.getMeetingContext();
    console.log('Meeting ID:', context.meetingID);
  } catch (error) {
    console.error('Not running inside Zoom:', error.message);
    showDemoMode();
  }
}
```

### Option B: CDN (Vanilla JS)

```html
<script src="https://appssdk.zoom.us/sdk.js"></script>

<script>
// CRITICAL: Do NOT declare "let zoomSdk" - the SDK defines window.zoomSdk globally
// Using "let zoomSdk = ..." causes: SyntaxError: redeclaration of non-configurable global property
let sdk = window.zoomSdk;  // Use a different variable name

async function init() {
  try {
    const configResponse = await sdk.config({
      capabilities: ['shareApp', 'getMeetingContext', 'getUserContext'],
      version: '0.16'
    });

    console.log('Running context:', configResponse.runningContext);
  } catch (error) {
    console.error('Not running inside Zoom:', error.message);
    showDemoMode();
  }
}

function showDemoMode() {
  document.body.innerHTML = '<h1>Preview Mode</h1><p>Open this app inside Zoom to use.</p>';
}

document.addEventListener('DOMContentLoaded', () => {
  init();
  setTimeout(() => { if (!sdk) showDemoMode(); }, 3000);
});
</script>
```

## Critical: Global Variable Conflict

The CDN script defines `window.zoomSdk` globally. **Do NOT redeclare it:**

```javascript
// WRONG - causes SyntaxError in Zoom's embedded browser
let zoomSdk = null;
zoomSdk = window.zoomSdk;

// CORRECT - use different variable name
let sdk = window.zoomSdk;

// ALSO CORRECT - NPM import (no conflict)
import zoomSdk from '@zoom/appssdk';
```

This only applies to the CDN approach. The NPM import creates a module-scoped variable, no conflict.

## Browser Preview / Demo Mode

The SDK only functions inside the Zoom client. When accessed in a regular browser:
- `window.zoomSdk` exists but `sdk.config()` throws an error
- Always implement try/catch with fallback UI
- Add timeout (3 seconds) in case SDK hangs

## URL Whitelisting (Required)

**Your app will NOT load in Zoom unless the domain is whitelisted.**

1. Go to [Zoom Marketplace](https://marketplace.zoom.us/)
2. Open your app -> **Feature** tab
3. Under **Zoom App**, find **Add Allow List**
4. Add your domain (e.g., `yourdomain.com` for production, `xxxxx.ngrok.io` for dev)

Without this, the Zoom client shows a blank panel with no error message.

## OAuth Scopes (Required)

Capabilities require matching OAuth scopes enabled in Marketplace:

| Capability | Required Scope |
|------------|----------------|
| `getMeetingContext` | `zoomapp:inmeeting` |
| `getUserContext` | `zoomapp:inmeeting` |
| `shareApp` | `zoomapp:inmeeting` |
| `openUrl` | `zoomapp:inmeeting` |
| `sendAppInvitation` | `zoomapp:inmeeting` |
| `runRenderingContext` | `zoomapp:inmeeting` |
| `authorize` | `zoomapp:inmeeting` |
| `getMeetingParticipants` | `zoomapp:inmeeting` |

**To add scopes:** Marketplace -> Your App -> **Scopes** tab -> Add required scopes.

Missing scopes = capability fails silently or throws error. Users must re-authorize if you add new scopes.

## Running Contexts

Your app runs in different surfaces within Zoom. The `configResponse.runningContext` tells you where:

| Context | Surface | Description |
|---------|---------|-------------|
| `inMeeting` | Meeting sidebar | Most common. Full meeting APIs available |
| `inMainClient` | Main client panel | Home tab. No meeting context APIs |
| `inWebinar` | Webinar sidebar | Host/panelist. Meeting + webinar APIs |
| `inImmersive` | Layers API | Full-screen custom rendering |
| `inCamera` | Camera mode | Virtual camera overlay |
| `inCollaborate` | Collaborate mode | Shared state context |
| `inPhone` | Zoom Phone | Phone call app |
| `inChat` | Team Chat | Chat sidebar |

See **[Running Contexts](concepts/running-contexts.md)** for context-specific behavior and APIs.

## SDK Initialization Pattern

Every Zoom App starts with `config()`:

```javascript
import zoomSdk from '@zoom/appssdk';

const configResponse = await zoomSdk.config({
  capabilities: [
    // List ALL APIs you will use
    'getMeetingContext',
    'getUserContext',
    'shareApp',
    'openUrl',
    'authorize',
    'onAuthorized'
  ],
  version: '0.16'
});

// configResponse contains:
// {
//   runningContext: 'inMeeting',
//   clientVersion: '5.x.x',
//   unsupportedApis: []  // APIs not supported in this client version
// }
```

**Rules:**
1. `config()` MUST be called before any other SDK method
2. Only capabilities listed in `config()` are available
3. Capabilities must match OAuth scopes in Marketplace
4. Check `unsupportedApis` for graceful degradation

## In-Client OAuth (Summary)

Best UX for authorization - no browser redirect:

```javascript
// 1. Get code challenge from your backend
const { codeChallenge, state } = await fetch('/api/auth/challenge').then(r => r.json());

// 2. Trigger in-client authorization
await zoomSdk.authorize({ codeChallenge, state });

// 3. Listen for authorization result
zoomSdk.addEventListener('onAuthorized', async (event) => {
  const { code, state } = event;
  // 4. Send code to backend for token exchange
  await fetch('/api/auth/token', {
    method: 'POST',
    body: JSON.stringify({ code, state })
  });
});
```

See **[In-Client OAuth Guide](examples/in-client-oauth.md)** for complete implementation.

## Layers API (Summary)

Build immersive video layouts and camera overlays:

```javascript
// Start immersive mode - replaces gallery view
await zoomSdk.runRenderingContext({ view: 'immersive' });

// Position participant video feeds
await zoomSdk.drawParticipant({
  participantUUID: 'user-uuid',
  x: 0, y: 0, width: 640, height: 480, zIndex: 1
});

// Add overlay images
await zoomSdk.drawImage({
  imageData: canvas.toDataURL(),
  x: 0, y: 0, width: 1280, height: 720, zIndex: 0
});

// Exit immersive mode
await zoomSdk.closeRenderingContext();
```

See **[Layers Immersive](examples/layers-immersive.md)** and **[Camera Mode](examples/layers-camera.md)**.

## Environment Variables

| Variable | Description | Where to Find |
|----------|-------------|---------------|
| `ZOOM_APP_CLIENT_ID` | App client ID | Marketplace -> App -> App Credentials |
| `ZOOM_APP_CLIENT_SECRET` | App client secret | Marketplace -> App -> App Credentials |
| `ZOOM_APP_REDIRECT_URI` | OAuth redirect URL | Your server URL + `/auth` |
| `SESSION_SECRET` | Cookie signing secret | Generate random string |
| `ZOOM_HOST` | Zoom host URL | `https://zoom.us` (or `https://zoomgov.com`) |

## Common APIs

| API | Description |
|-----|-------------|
| `config()` | Initialize SDK, request capabilities |
| `getMeetingContext()` | Get meeting ID, topic, status |
| `getUserContext()` | Get user name, role, participant ID |
| `getRunningContext()` | Get current running context |
| `getMeetingParticipants()` | List participants |
| `shareApp()` | Share app screen with participants |
| `openUrl({ url })` | Open URL in external browser |
| `sendAppInvitation()` | Invite users to open your app |
| `authorize()` | Trigger In-Client OAuth |
| `connect()` | Connect to other app instances |
| `postMessage()` | Send message to connected instances |
| `runRenderingContext()` | Start Layers API (immersive/camera) |
| `expandApp({ action })` | Expand/collapse app panel |
| `showNotification()` | Show notification in Zoom |

## Complete Documentation Library

### Core Concepts
- **[Architecture](concepts/architecture.md)** - Frontend/backend pattern, embedded browser, deep linking, X-Zoom-App-Context
- **[Running Contexts](concepts/running-contexts.md)** - All contexts, context-specific APIs, multi-instance communication
- **[Security](concepts/security.md)** - OWASP headers, CSP, cookie security, PKCE, token storage

### Complete Examples
- **[Quick Start](examples/quick-start.md)** - Hello World Express + SDK app
- **[In-Client OAuth](examples/in-client-oauth.md)** - PKCE authorization flow
- **[Layers Immersive](examples/layers-immersive.md)** - Custom video layouts
- **[Camera Mode](examples/layers-camera.md)** - Virtual camera overlays
- **[Collaborate Mode](examples/collaborate-mode.md)** - Shared state across participants
- **[Guest Mode](examples/guest-mode.md)** - Unauthenticated/authenticated/authorized states
- **[Breakout Rooms](examples/breakout-rooms.md)** - Room detection and cross-room state
- **[App Communication](examples/app-communication.md)** - connect + postMessage between instances

### Troubleshooting
- **[Common Issues](troubleshooting/common-issues.md)** - Quick diagnostics and error codes
- **[Debugging](troubleshooting/debugging.md)** - Local dev, ngrok, browser preview
- **[Migration](troubleshooting/migration.md)** - SDK version upgrade notes

### References
- **[API Reference](references/apis.md)** - All 100+ SDK methods
- **[Events Reference](references/events.md)** - All SDK event listeners
- **[Layers API Reference](references/layers-api.md)** - Drawing and rendering methods
- **[OAuth Reference](references/oauth.md)** - OAuth flows for Zoom Apps
- **[Zoom Mail](references/zmail-sdk.md)** - Mail plugin integration

## Sample Repositories

### Official (by Zoom)

| Repository | Type | Last Updated | Status | SDK Version |
|-----------|------|-------------|--------|-------------|
| [zoomapps-sample-js](https://github.com/zoom/zoomapps-sample-js) | Hello World (Vanilla JS) | Dec 2025 | Active | ^0.16.26 |
| [zoomapps-advancedsample-react](https://github.com/zoom/zoomapps-advancedsample-react) | Advanced (React + Redis) | Oct 2025 | Active | 0.16.0 |
| [zoomapps-customlayout-js](https://github.com/zoom/zoomapps-customlayout-js) | Layers API | Nov 2023 | Stale | ^0.16.8 |
| [zoomapps-texteditor-vuejs](https://github.com/zoom/zoomapps-texteditor-vuejs) | Collaborate (Vue + Y.js) | Oct 2023 | Stale | ^0.16.7 |
| [zoomapps-serverless-vuejs](https://github.com/zoom/zoomapps-serverless-vuejs) | Serverless (Firebase) | Aug 2024 | Stale | ^0.16.21 |
| [zoomapps-cameramode-vuejs](https://github.com/zoom/zoomapps-cameramode-vuejs) | Camera Mode | - | - | - |
| [zoomapps-workshop-sample](https://github.com/zoom/zoomapps-workshop-sample) | Workshop | - | - | - |

**Recommended for new projects:** Use `@zoom/appssdk` version `^0.16.26`.

### Community

| Type | Repository | Description |
|------|------------|-------------|
| Library | [harvard-edtech/zaccl](https://github.com/harvard-edtech/zaccl) | Zoom App Complete Connection Library |

**Full list**: See [general/references/community-repos.md](../general/references/community-repos.md)

### Learning Path

1. **Start**: `zoomapps-sample-js` - Simplest, most up-to-date
2. **Advanced**: `zoomapps-advancedsample-react` - Comprehensive (In-Client OAuth, Guest Mode, Collaborate)
3. **Specialized**: Pick based on feature (Layers, Serverless, Camera Mode)

## Critical Gotchas (From Real Development)

### 1. Global Variable Conflict
The CDN script defines `window.zoomSdk`. Declaring `let zoomSdk` in your code causes `SyntaxError: redeclaration of non-configurable global property`. Use `let sdk = window.zoomSdk` or the NPM import.

### 2. Domain Allowlist
Your app URL **must** be in the Marketplace domain allowlist. Without it, Zoom shows a blank panel with no error. Also add `appssdk.zoom.us` and any CDN domains you use.

### 3. Capabilities Must Be Listed
Only APIs listed in `config({ capabilities: [...] })` are available. Calling an unlisted API throws an error. This is also true for event listeners.

### 4. SDK Only Works Inside Zoom
`zoomSdk.config()` throws outside the Zoom client. Always wrap in try/catch with browser fallback:
```javascript
try { await zoomSdk.config({...}); } catch { showBrowserPreview(); }
```

### 5. ngrok URL Changes
Free ngrok URLs change on restart. You must update 4 places in Marketplace: Home URL, Redirect URL, OAuth Allow List, Domain Allow List. Consider ngrok paid plan for stable subdomain.

### 6. In-Client OAuth vs Web OAuth
Use `zoomSdk.authorize()` (In-Client) for best UX - no browser redirect. Only fall back to web redirect for initial install from Marketplace.

### 7. Camera Mode CEF Race Condition
Camera mode uses CEF which takes time to initialize. `drawImage`/`drawWebView` may fail if called too early. Implement retry with exponential backoff.

### 8. Cookie Configuration
Zoom's embedded browser requires cookies with `SameSite=None` and `Secure=true`. Without this, sessions break silently.

### 9. State Validation
Always validate the OAuth `state` parameter to prevent CSRF attacks. Generate cryptographically random state, store it, and verify on callback.

## Resources

- **Official docs**: https://developers.zoom.us/docs/zoom-apps/
- **SDK reference**: https://appssdk.zoom.us/
- **NPM package**: https://www.npmjs.com/package/@zoom/appssdk
- **Developer forum**: https://devforum.zoom.us/
- **GitHub SDK source**: https://github.com/zoom/appssdk

---

**Need help?** Start with Integrated Index section below for complete navigation.

---

## Integrated Index

_This section was migrated from `SKILL.md`._

## Quick Start Path

**If you're new to Zoom Apps, follow this order:**

1. **Run preflight checks first** -> [RUNBOOK.md](RUNBOOK.md)

2. **Read the architecture** -> [concepts/architecture.md](concepts/architecture.md)
   - Frontend/backend pattern, embedded browser, deep linking
   - Understand how Zoom loads and communicates with your app

3. **Build your first app** -> [examples/quick-start.md](examples/quick-start.md)
   - Complete Express + SDK Hello World
   - ngrok setup for local development

4. **Understand running contexts** -> [concepts/running-contexts.md](concepts/running-contexts.md)
   - Where your app runs (inMeeting, inMainClient, inWebinar, etc.)
   - Context-specific APIs and limitations

5. **Implement OAuth** -> [examples/in-client-oauth.md](examples/in-client-oauth.md)
   - In-Client OAuth with PKCE (best UX)
   - Token exchange and storage

6. **Add features** -> [references/apis.md](references/apis.md)
   - 100+ SDK methods organized by category
   - Code examples for each

7. **Troubleshoot** -> [troubleshooting/common-issues.md](troubleshooting/common-issues.md)
   - Quick diagnostics for common problems

---

## Documentation Structure

```
zoom-apps-sdk/
├── SKILL.md                           # Main skill overview
├── SKILL.md                           # This file - navigation guide
│
├── concepts/                          # Core architectural patterns
│   ├── architecture.md               # Frontend/backend, embedded browser, OAuth flow
│   ├── running-contexts.md           # Where your app runs + context-specific APIs
│   └── security.md                   # OWASP headers, CSP, data access layers
│
├── examples/                          # Complete working code
│   ├── quick-start.md                # Hello World - minimal Express + SDK app
│   ├── in-client-oauth.md            # In-Client OAuth with PKCE
│   ├── layers-immersive.md           # Layers API - immersive mode (custom layouts)
│   ├── layers-camera.md              # Layers API - camera mode (virtual camera)
│   ├── collaborate-mode.md           # Collaborate mode (shared state)
│   ├── guest-mode.md                 # Guest mode (unauthenticated -> authorized)
│   ├── breakout-rooms.md             # Breakout room integration
│   └── app-communication.md          # connect + postMessage between instances
│
├── troubleshooting/                   # Problem solving guides
│   ├── common-issues.md              # Quick diagnostics, error codes
│   ├── debugging.md                  # Local dev setup, ngrok, browser preview
│   └── migration.md                  # SDK version migration notes
│
└── references/                        # Reference documentation
    ├── apis.md                        # Complete API reference (100+ methods)
    ├── events.md                      # All SDK events
    ├── layers-api.md                  # Layers API detailed reference
    ├── oauth.md                       # OAuth flows for Zoom Apps
    └── zmail-sdk.md                   # Zoom Mail integration
```

---

## By Use Case

### I want to build a basic Zoom App
1. [Architecture](concepts/architecture.md) - Understand the pattern
2. [Quick Start](examples/quick-start.md) - Build Hello World
3. [In-Client OAuth](examples/in-client-oauth.md) - Add authorization
4. [Security](concepts/security.md) - Required headers

### I want immersive video layouts (Layers API)
1. [Layers Immersive](examples/layers-immersive.md) - Custom video positions
2. [Layers API Reference](references/layers-api.md) - All drawing methods
3. [App Communication](examples/app-communication.md) - Sync layout across participants

### I want a virtual camera overlay
1. [Camera Mode](examples/layers-camera.md) - Camera mode rendering
2. [Layers API Reference](references/layers-api.md) - Drawing methods

### I want real-time collaboration
1. [Collaborate Mode](examples/collaborate-mode.md) - Shared state APIs
2. [App Communication](examples/app-communication.md) - Instance messaging

### I want guest/anonymous access
1. [Guest Mode](examples/guest-mode.md) - Three authorization states
2. [In-Client OAuth](examples/in-client-oauth.md) - promptAuthorize flow

### I want breakout room support
1. [Breakout Rooms](examples/breakout-rooms.md) - Room detection and state sync

### I want to sync between main client and meeting
1. [App Communication](examples/app-communication.md) - connect + postMessage
2. [Running Contexts](concepts/running-contexts.md) - Multi-instance behavior

### I want serverless deployment
1. [Quick Start](examples/quick-start.md) - Understand the base pattern first
2. Sample: [zoomapps-serverless-vuejs](https://github.com/zoom/zoomapps-serverless-vuejs) - Firebase pattern

### I want to add Zoom Mail integration
1. [Zoom Mail Reference](references/zmail-sdk.md) - REST API + mail plugins

### I'm getting errors
1. [Common Issues](troubleshooting/common-issues.md) - Quick diagnostic table
2. [Debugging](troubleshooting/debugging.md) - Local dev setup, DevTools
3. [Migration](troubleshooting/migration.md) - Version compatibility

---

## Most Critical Documents

### 1. Architecture (FOUNDATION)
**[concepts/architecture.md](concepts/architecture.md)**

Understand how Zoom Apps work: Frontend in embedded browser, backend for OAuth/API, SDK as the bridge. Without this, nothing else makes sense.

### 2. Quick Start (FIRST APP)
**[examples/quick-start.md](examples/quick-start.md)**

Complete working code. Get something running before diving into advanced features.

### 3. Common Issues (MOST COMMON PROBLEMS)
**[troubleshooting/common-issues.md](troubleshooting/common-issues.md)**

90% of Zoom Apps issues are: domain allowlist, global variable conflict, or missing capabilities.

---

## Key Learnings

### Critical Discoveries:

1. **Global Variable Conflict is the #1 Gotcha**
   - CDN script defines `window.zoomSdk` globally
   - `let zoomSdk = ...` causes SyntaxError in Zoom's browser
   - Use `let sdk = window.zoomSdk` or NPM import

2. **Domain Allowlist is Non-Negotiable**
   - App shows blank panel with zero error if domain not whitelisted
   - Must include your domain AND `appssdk.zoom.us` AND any CDN domains
   - ngrok URLs change on restart - must update Marketplace each time

3. **config() Gates Everything**
   - Must be called first, must list all capabilities
   - Unlisted capabilities throw errors
   - Check `unsupportedApis` for client version compatibility

4. **In-Client OAuth > Web OAuth for UX**
   - `authorize()` keeps user in Zoom (no browser redirect)
   - Web redirect only needed for initial Marketplace install
   - Always implement PKCE (code_verifier + code_challenge)

5. **Two App Instances Can Run Simultaneously**
   - Main client instance + meeting instance
   - Use `connect()` + `postMessage()` to sync between them
   - Pre-meeting setup in main client, use in meeting

6. **Camera Mode Has CEF Quirks**
   - CEF initialization takes time
   - Draw calls may fail if too early
   - Use retry with exponential backoff

7. **Cookie Settings Matter**
   - `SameSite=None` + `Secure=true` required
   - Without this, sessions silently fail in embedded browser

---

## Quick Reference

### "App shows blank panel"
-> [Domain Allowlist](troubleshooting/common-issues.md) - add domain to Marketplace

### "SyntaxError: redeclaration"
-> [Global Variable](troubleshooting/common-issues.md) - use `let sdk = window.zoomSdk`

### "config() throws error"
-> [Browser Preview](troubleshooting/debugging.md) - SDK only works inside Zoom

### "API call fails silently"
-> [OAuth Scopes](troubleshooting/common-issues.md) - add required scopes in Marketplace

### "How do I implement [feature]?"
-> [API Reference](references/apis.md) - find the method, check capabilities needed

### "How do I test locally?"
-> [Debugging Guide](troubleshooting/debugging.md) - ngrok + Marketplace config

---

## Document Version

Based on **@zoom/appssdk v0.16.x** (latest: 0.16.26+)

---

**Happy coding!**

Start with [Architecture](concepts/architecture.md) to understand the pattern, then [Quick Start](examples/quick-start.md) to build your first app.
````

</details>
