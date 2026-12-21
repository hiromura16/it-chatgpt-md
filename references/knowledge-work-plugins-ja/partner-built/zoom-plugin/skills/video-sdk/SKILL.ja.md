# 映像SDK

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/SKILL.md`

## 定義情報

- 登録名　`build-zoom-video-sdk-app`
- 用途　ZoomビデオSDKのリファレンススキル。ユーザーが実際のZoom会議ではなく、動画体験をフルコントロールする必要がある場合は、カスタムセッションワークフローにルーティングした後に使用します。
呼び出しの例
  - 「カスタムビデオ」
  - 「ビデオSDK」
  - 「動画アプリのビルド」
  - 「ビデオセッション」
  - 「ビデオチャット」
  - 「ビデオコール」
  - 「ビデオ会議」
  - 「カスタムビデオui」
  - 「Twitterスペース」
  - 「クラブハウスの代替」
  - 「お客さん専用室」
  - 「画面共有」
  - 「仮想背景」
  - 「native video sdk」の動画をアップしました。


# /build-zoom-video-sdk-app

完全カスタム映像セッション製品の背景参照。会議SDKとビデオSDKの境界がまだ不明な場合は、優先`plan-zoom-product`を最初に読みます。

Zoomのインフラを活用したカスタムビデオ体験を制作。

## 硬いルーティングガードレール(最初に読む)

- ユーザーがカスタムリアルタイムのビデオアプリの動作(トピック/セッション参加、カスタムレンダリング、添付/削除)を要求する場合、ビデオSDKへのルート。
- ビデオSDKの参加フローにRESTミーティングエンドポイントを切り替えないでください。
- ビデオSDKは、ミーティングID、`join_url`、またはSDKの参加ペイロードフィールド( `meetingNumber` 、 `passWord` )を使用しません。

## SDKとビデオSDKのミーティング

| 機能 | 会議SDK | 映像SDK |
|---------|-------------|-----------|
| UI | デフォルトZoomUIまたはカスタムUI | **完全なカスタムUI**(ビルド) |
| 体験体験 | Zoom会議 | ビデオセッション |
| ブランディング | 限られたカスタム化 | **フルブランディングコントロール** |
| 仕様 | フルZoom機能 | コアビデオ機能 |

## UIオプション(Web)

ビデオSDKはあなたに与えます **UI を完全に制御**:

| 選択オプション | 説明 |
|--------|-------------|
| **UIツールキット** | プレビルドされた React コンポーネント (ローコード) |
| **カスタムUI** | SDK API を使用して独自の UI を構築 |

## 前提条件

- マーケットプレイスからビデオSDKの資格情報をZoom
- SDKキーとシークレット
- Web開発環境

> **OAuth やシグネチャの助けが必要ですか?** 認証フローの [zoom-oauth](../oauth/SKILL.ja.md) スキルを参照してください。

> **事前にウェブ上で診断を行なう必要がありますか?** [probe-sdk](../probe-sdk/SKILL.ja.md) でビデオ SDK `join()` が初めての不具合を削減する

> **トラブルシューティングを高速に開始:** ディープデバッグの前に [5分ランブック](RUNBOOK.md) を使用します。

## クイックスタート(Web)

### NPM 利用(Vite/Webpack のようなバンドラー)

``````text
import ZoomVideo from '@zoom/videosdk';

const client = ZoomVideo.createClient();
await client.init('en-US', 'Global', { patchJsMedia: true });
await client.join(topic, signature, userName, password);

// 重要:getMediaStream() のみ AFTER 参加を動作します()
const stream = client.getMediaStream();
await stream.startVideo();
await stream.startAudio();
``````

### CDN 利用(バンドルなし)

> **警告: 広告ブロッカーは `source.zoom.us` をブロックします** . SDKを自動ホストして問題を回避します。

``````text
# SDKをローカルでダウンロード
curl "https://source.zoom.us/videosdk/zoom-video-1.12.0.min.js" -o js/zoom-video-sdk.min.js
``````

``````text
<script src="js/zoom-video-sdk.min.js"></script>
``````

``````text
// CDNはWebVideoSDK、ZoomVideoとしてエクスポートします
// .default プロパティを使用する必要があります。
const ZoomVideo = WebVideoSDK.default;
const client = ZoomVideo.createClient();

await client.init('en-US', 'Global', { patchJsMedia: true });
await client.join(topic, signature, userName, password);

// 重要:getMediaStream() のみ AFTER 参加を動作します()
const stream = client.getMediaStream();
await stream.startVideo();
await stream.startAudio();
``````

### CDN(レースコンディション修正)によるESモジュール

CDN で `&lt;script type="module">` を使うと、SDK が読み込まれない場合があります。

``````text
// ご使用前にSDKをロードするのを待ちます
function waitForSDK(timeout = 10000) {
  return new Promise((resolve, reject) => {
    if (typeof WebVideoSDK !== 'undefined') {
      resolve();
      return;
    }
    const start = Date.now();
    const check = setInterval(() => {
      if (typeof WebVideoSDK !== 'undefined') {
        clearInterval(check);
        resolve();
      } else if (Date.now() - start > timeout) {
        clearInterval(check);
        reject(new Error('SDK failed to load'));
      }
    }, 100);
  });
}

// 使い方
await waitForSDK();
const ZoomVideo = WebVideoSDK.default;
const client = ZoomVideo.createClient();
``````

## SDK のライフサイクル(CRITICAL ORDER)

SDKには、厳しいライフサイクルがあります。その違反により、サイレント障害が発生します。

``````text
1. クライアントを作成します。: client = ZoomVideo.createClient()
2. 初期化: client.init('en-US', 'Global', オプション) を待ちます。
3. セッションに参加: client.join(トピック、シグネチャ、userName、パスワード)を待っています。
4. ストリームを取得する: stream = client.getMediaStream() ← AFTER JOINだけ
5. スタートメディア: await stream.startVideo() / await stream.startAudio()
``````

**一般的な間違い(無声失敗):**

``````text
// 〇 WRONG: 参加前にストリームを取得する
const client = ZoomVideo.createClient();
await client.init('en-US', 'Global');
const stream = client.getMediaStream();  // 未定義の返事
await client.join(...);

// ✅ CORRECT:参加後の流れを手に入れよう
const client = ZoomVideo.createClient();
await client.init('en-US', 'Global');
await client.join(...);
const stream = client.getMediaStream();  // 作品紹介
``````

## ビデオレンダリング(イベント駆動)

**SDKはイベント駆動です。** 必要に応じてイベントを聴く必要があります。

### 使用 `attachVideo()` 利用しない `renderVideo()`

``````text
import { VideoQuality } from '@zoom/videosdk';

// カメラを始動
await stream.startVideo();

// 添付ビデオ - DOM に付随する要素を返す
const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
container.appendChild(element);

// いつ完了したらか
await stream.detachVideo(userId);
``````

### 必須イベント

``````text
// 他の人の参加者のビデオがオン/オフに変わるとき
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  if (action === 'Start') {
    const el = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(el);
  } else {
    await stream.detachVideo(userId);
  }
});

// 参加者が参加/退会する際
client.on('user-added', (payload) => { /* 詳細は、bVideoOn */
client.on('user-removed', (payload) => { stream.detachVideo(payload.userId); });
``````

完全なイベント処理パターンについては、 [web/references/web.md](web/references/web.md) を参照してください。

## 基本概念

| コンセプト | 説明 |
|---------|-------------|
| セッション | ビデオセッション(ミーティングではなく) |
| トピック | セッション識別子(選択した文字列) |
| 会員規約 | 認可のためのJWT |
| MediaStream | 可聴周波/ビデオ ストリーム制御 |

## セッション作成モデル

**重要** : 事前にビデオSDKセッションが作成されます。 **just-in-time** , 事前にありません。

| ビジョン | 映像SDK | 会議SDK |
|--------|-----------|-------------|
| 事前準備 | 必須項目 | API でミーティングを最初に作成する |
| セッション開始 | 参加者はトピックと参加します | 既存のミーティング ID をご登録ください。 |
| トピック | 任意の文字列(それを定義します) | API からのミーティング ID |
| シュケジューリング | N/A - セッションはアドホックです | 会議は予定することができます |

### セッションの仕組み

1. **事前の処理は必要ありません** セッションは参加するまで存在しません
2. **トピック = セッションID** : 参加する参加者は同じ `topic` string 同じセッションに参加
3. **まずは参加して、** : 参加者が初めて参加したときにセッションを作成
4. **会議IDなし** : Zoom会議で数値ミーティングIDが表示されない

``````text
// 初回参加時にセッションをオンザフライで作成
// 任意の文字列はトピックであることができます - それはセッション識別子になります
await client.join('my-custom-session-123', signature, 'User Name');

// SAME トピックを使用して、SAME セッションに参加します。
await client.join('my-custom-session-123', signature, 'Another User');
``````

### 署名エンドポイントセットアップ

署名エンドポイントは、CORSの問題なくフロントエンドからアクセス可能でなければなりません。

**オプション1:同じOriginプロキシ(推奨)**

``````text
# Nginx の設定
location /api/ {
    proxy_pass http://YOUR_BACKEND_HOST:3005/api/;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
}
``````

``````text
// フロントエンドは、相対URL(同じ起源)を使用します
const response = await fetch('/api/signature', { ... });
``````

**オプション2: CORSの構成**

``````text
// Express.js バックエンド
const cors = require('cors');
app.use(cors({
  origin: ['https://your-domain.com'],
  credentials: true
}));
``````

**警告:** 混合コンテンツ(HTTPSページ→HTTP API)はブラウザでブロックされます。

## 利用例

| ユースケース | 説明 |
|----------|-------------|
| [ビデオSDK BYOS(独自のストレージ)](../general/use-cases/video-sdk-bring-your-own-storage.md) | 録音をS3バケットに直接保存 |

## BYOS(独自のストレージ)

ビデオSDK機能 - Zoomはクラウド録画を保存します **直接** Amazon S3 の Bucket に。ダウンロードは不要です。

> **公式の文書:** https://developers.zoom.us/docs/build/storage/

**前提条件:**
- クラウド録画アドオン(ユニバーサルクレジットを含む)でのビデオSDKアカウント
- AWS S3バケット

**認証オプション:**
1. **AWSアクセスキー** - より簡単な設定
2. **クロスアカウントアクセス** - より安全な(IAMの役割を仮定)

**S3 パス構造:**
``````text
バケット/{バックネーム}/cmr/byos/{YYY}/{MM}/{DD}/{GUID}/ cmr_byos /
``````

**主な利点:**
- ゼロダウンロード帯域幅コスト
- 録音中の直接ストレージ
- 設定のみの設定(Webhook/downloadコードは必要ありません)

**セットアップの場所:** 開発者ポータル → アカウント設定 → 一般 → 通信コンテンツストレージの場所

設定ガイドの完全設定は[../general/use-cases/video-sdk-bring-your-own-storage.md](../general/use-cases/video-sdk-bring-your-own-storage.md)を参照してください。

## 詳細な参照

### UI&コンポーネント
- [references/ui-toolkit.md](references/ui-toolkit.md) - 事前ビルドされたUIコンポーネント(Web)
- [references/triage-intake.md](references/triage-intake.md) - まずは質問をすること(バグレポートを回答に返す)
- [references/session-lifecycle.md](references/session-lifecycle.md) - 正しいAPIの注文 + イベント主導のレンダリング
- [references/licensing-and-entitlements.md](references/licensing-and-entitlements.md) - ライセンス/管理者の前提条件
- [references/token-contract-test-spec.md](references/token-contract-test-spec.md) - 共有バックエンドトークン契約とクロスプラットフォームの煙テスト

### プラットフォームガイド
- [references/authorization.md](references/authorization.md) - ビデオSDK JWT生成
- [web/SKILL.md](web/SKILL.ja.md) - WebビデオSDK(JavaScript/TypeScript)
  - [web/SKILL.md](web/SKILL.ja.md) - 完全な文書のナビゲーション
  - [web/examples/react-hooks.md](web/examples/react-hooks.md) - オフィシャルReact のホックライブラリ
  - [web/examples/framework-integrations.md](web/examples/framework-integrations.md) - Next.js, Vue/Nuxt パターン
- [react-native/SKILL.md](react-native/SKILL.ja.md) - ネイティブビデオSDK(モバイルラッパー、ヘルパー/イベントアーキテクチャ)
  - [react-native/SKILL.md](react-native/SKILL.ja.md) - React ネイティブのドキュメントナビゲーション
  - [react-native/examples/session-join-pattern.md](react-native/examples/session-join-pattern.md) - トークン化されたセッションがフローに参加
- [flutter/SKILL.md](flutter/SKILL.ja.md) - Flutter Video SDK(モバイルラッパー、イベント駆動アーキテクチャ)
  - [flutter/SKILL.md](flutter/SKILL.ja.md) - フラッタのドキュメントナビゲーション
  - [flutter/examples/session-join-pattern.md](flutter/examples/session-join-pattern.md) - トークン化されたセッションがフローに参加
- [android/SKILL.md](android/SKILL.ja.md) - AndroidのビデオSDK(ネイティブモバイルカスタムUI、トークンセッション)
- [ios/SKILL.md](ios/SKILL.ja.md) - iOSのビデオSDK(ネイティブモバイルカスタムUI、デリゲート駆動のライフサイクル)
- [macos/SKILL.md](macos/SKILL.ja.md) - macOS Video SDK(デスクトップネイティブアプリ、カスタムセッションウィンドウ)
- [unity/SKILL.md](unity/SKILL.ja.md) - Unity Video SDK のラッパー(ゲームエンジンの統合、シーン主導のUX)
- [linux/SKILL.md](linux/SKILL.ja.md) - LinuxのビデオSDKの概要(C++ヘッドレスボット)
- [linux/linux.md](linux/linux.md) - Linux C++ SDK(ヘッドレスボット、生媒体キャプチャ/インジェクション)
- [linux/references/linux-reference.md](linux/references/linux-reference.md) - Linux API リファレンス
- [windows/SKILL.md](windows/SKILL.ja.md) - Windows C++ SDK(デスクトップアプリケーション、生媒体キャプチャ/インジェクション)
- [windows/references/windows-reference.md](windows/references/windows-reference.md) - Windows API リファレンス
- [references/troubleshooting.md](references/troubleshooting.md) - 一般的な問題とソリューション
- [references/forum-top-questions.md](references/forum-top-questions.md) - 一般的なフォーラムの質問パターン(カバーするもの)

## サンプルリポジトリ

### 公式(Zoom)

| 種類 | リポジトリ | 星の星 |
|------|------------|-------|
| コンテンツ | [videosdk-web-sample](https://github.com/zoom/videosdk-web-sample) | 137 |
| コンテンツ | [videosdk-web](https://github.com/zoom/videosdk-web) | 56 |
| 認証 | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) | 23 |
| UI Toolkit Web ツールキット | [videosdk-zoom-ui-toolkit-web](https://github.com/zoom/videosdk-zoom-ui-toolkit-web) | 17 |
| UI Toolkit React の使い方 | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) | 17 |
| Next.js | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) | 16 |
| テレヘルス | [VideoSDK-Web-Telehealth - ビデオSDK - Web - テレヘルス](https://github.com/zoom/VideoSDK-Web-Telehealth) | 11 |
| リリース | [videosdk-linux-raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample) | - |

**完全なリスト** : 参照 [general/references/community-repos.md](../general/references/community-repos.md)

## 参考資料

- **公式ドキュメント**: https://developers.zoom.us/docs/video-sdk/
- **開発者フォーラム**: https://devforum.zoom.us/

## 環境変数

- おすすめ [references/environment-variables.md](references/environment-variables.md) 標準化のため `.env` キーと各値のどこから検索するか

## Linux オペレーション

- [linux/RUNBOOK.md](linux/RUNBOOK.md) - Linuxプラットフォームのプリフライトとデバッグチェックリスト。

---

<details>
<summary>原文を開く</summary>

````text
---
name: build-zoom-video-sdk-app
description: Reference skill for Zoom Video SDK. Use after routing to a custom-session workflow when the user needs full control over the video experience rather than an actual Zoom meeting.
triggers:
  - "custom video"
  - "video sdk"
  - "build video app"
  - "video session"
  - "video chat"
  - "video call"
  - "video conferencing"
  - "custom video ui"
  - "twitter spaces"
  - "clubhouse alternative"
  - "audio-only room"
  - "screen sharing"
  - "virtual background"
  - "native video sdk"
---

# /build-zoom-video-sdk-app

Background reference for fully custom video-session products. Prefer `plan-zoom-product` first when the boundary between Meeting SDK and Video SDK is still unclear.

Build custom video experiences powered by Zoom's infrastructure.

## Hard Routing Guardrail (Read First)

- If the user asks for custom real-time video app behavior (topic/session join, custom rendering, attach/detach), route to Video SDK.
- Do not switch to REST meeting endpoints for Video SDK join flows.
- Video SDK does not use Meeting IDs, `join_url`, or Meeting SDK join payload fields (`meetingNumber`, `passWord`).

## Meeting SDK vs Video SDK

| Feature | Meeting SDK | Video SDK |
|---------|-------------|-----------|
| UI | Default Zoom UI or Custom UI | **Fully custom UI** (you build it) |
| Experience | Zoom meetings | Video sessions |
| Branding | Limited customization | **Full branding control** |
| Features | Full Zoom features | Core video features |

## UI Options (Web)

Video SDK gives you **full control over the UI**:

| Option | Description |
|--------|-------------|
| **UI Toolkit** | Pre-built React components (low-code) |
| **Custom UI** | Build your own UI using the SDK APIs |

## Prerequisites

- Zoom Video SDK credentials from Marketplace
- SDK Key and Secret
- Web development environment

> **Need help with OAuth or signatures?** See the **[zoom-oauth](../oauth/SKILL.md)** skill for authentication flows.

> **Need pre-join diagnostics on web?** Use **[probe-sdk](../probe-sdk/SKILL.md)** before Video SDK `join()` to reduce first-minute failures.

> **Start troubleshooting fast:** Use the **[5-Minute Runbook](RUNBOOK.md)** before deep debugging.

## Quick Start (Web)

### NPM Usage (Bundler like Vite/Webpack)

```javascript
import ZoomVideo from '@zoom/videosdk';

const client = ZoomVideo.createClient();
await client.init('en-US', 'Global', { patchJsMedia: true });
await client.join(topic, signature, userName, password);

// IMPORTANT: getMediaStream() ONLY works AFTER join()
const stream = client.getMediaStream();
await stream.startVideo();
await stream.startAudio();
```

### CDN Usage (No Bundler)

> **WARNING: Ad blockers block `source.zoom.us`**. Self-host the SDK to avoid issues.

```bash
# Download SDK locally
curl "https://source.zoom.us/videosdk/zoom-video-1.12.0.min.js" -o js/zoom-video-sdk.min.js
```

```html
<script src="js/zoom-video-sdk.min.js"></script>
```

```javascript
// CDN exports as WebVideoSDK, NOT ZoomVideo
// Must use .default property
const ZoomVideo = WebVideoSDK.default;
const client = ZoomVideo.createClient();

await client.init('en-US', 'Global', { patchJsMedia: true });
await client.join(topic, signature, userName, password);

// IMPORTANT: getMediaStream() ONLY works AFTER join()
const stream = client.getMediaStream();
await stream.startVideo();
await stream.startAudio();
```

### ES Module with CDN (Race Condition Fix)

When using `<script type="module">` with CDN, SDK may not be loaded yet:

```javascript
// Wait for SDK to load before using
function waitForSDK(timeout = 10000) {
  return new Promise((resolve, reject) => {
    if (typeof WebVideoSDK !== 'undefined') {
      resolve();
      return;
    }
    const start = Date.now();
    const check = setInterval(() => {
      if (typeof WebVideoSDK !== 'undefined') {
        clearInterval(check);
        resolve();
      } else if (Date.now() - start > timeout) {
        clearInterval(check);
        reject(new Error('SDK failed to load'));
      }
    }, 100);
  });
}

// Usage
await waitForSDK();
const ZoomVideo = WebVideoSDK.default;
const client = ZoomVideo.createClient();
```

## SDK Lifecycle (CRITICAL ORDER)

The SDK has a strict lifecycle. Violating it causes silent failures.

```
1. Create client:     client = ZoomVideo.createClient()
2. Initialize:        await client.init('en-US', 'Global', options)
3. Join session:      await client.join(topic, signature, userName, password)
4. Get stream:        stream = client.getMediaStream()  ← ONLY AFTER JOIN
5. Start media:       await stream.startVideo() / await stream.startAudio()
```

**Common Mistake (Silent Failure):**

```javascript
// ❌ WRONG: Getting stream before joining
const client = ZoomVideo.createClient();
await client.init('en-US', 'Global');
const stream = client.getMediaStream();  // Returns undefined!
await client.join(...);

// ✅ CORRECT: Get stream after joining
const client = ZoomVideo.createClient();
await client.init('en-US', 'Global');
await client.join(...);
const stream = client.getMediaStream();  // Works!
```

## Video Rendering (Event-Driven)

**The SDK is event-driven.** You must listen for events and render videos accordingly.

### Use `attachVideo()` NOT `renderVideo()`

```javascript
import { VideoQuality } from '@zoom/videosdk';

// Start your camera
await stream.startVideo();

// Attach video - returns element to append to DOM
const element = await stream.attachVideo(userId, VideoQuality.Video_360P);
container.appendChild(element);

// Detach when done
await stream.detachVideo(userId);
```

### Required Events

```javascript
// When other participant's video turns on/off
client.on('peer-video-state-change', async (payload) => {
  const { action, userId } = payload;
  if (action === 'Start') {
    const el = await stream.attachVideo(userId, VideoQuality.Video_360P);
    container.appendChild(el);
  } else {
    await stream.detachVideo(userId);
  }
});

// When participants join/leave
client.on('user-added', (payload) => { /* check bVideoOn */ });
client.on('user-removed', (payload) => { stream.detachVideo(payload.userId); });
```

See [web/references/web.md](web/references/web.md) for complete event handling patterns.

## Key Concepts

| Concept | Description |
|---------|-------------|
| Session | Video session (not a meeting) |
| Topic | Session identifier (any string you choose) |
| Signature | JWT for authorization |
| MediaStream | Audio/video stream control |

## Session Creation Model

**Important**: Video SDK sessions are created **just-in-time**, not in advance.

| Aspect | Video SDK | Meeting SDK |
|--------|-----------|-------------|
| Pre-creation | NOT required | Create meeting via API first |
| Session start | First participant joins with topic | Join existing meeting ID |
| Topic | Any string (you define it) | Meeting ID from API |
| Scheduling | N/A - sessions are ad-hoc | Meetings can be scheduled |

### How Sessions Work

1. **No pre-creation needed**: Sessions don't exist until someone joins
2. **Topic = Session ID**: Any participants joining with the same `topic` string join the same session
3. **First join creates it**: The session is created when the first participant joins
4. **No meeting ID**: There's no numeric meeting ID like in Zoom Meetings

```javascript
// Session is created on-the-fly when first user joins
// Any string can be the topic - it becomes the session identifier
await client.join('my-custom-session-123', signature, 'User Name');

// Other participants join the SAME session by using the SAME topic
await client.join('my-custom-session-123', signature, 'Another User');
```

### Signature Endpoint Setup

The signature endpoint must be accessible from your frontend without CORS issues.

**Option 1: Same-Origin Proxy (Recommended)**

```nginx
# Nginx config
location /api/ {
    proxy_pass http://YOUR_BACKEND_HOST:3005/api/;
    proxy_http_version 1.1;
    proxy_set_header Host $host;
}
```

```javascript
// Frontend uses relative URL (same origin)
const response = await fetch('/api/signature', { ... });
```

**Option 2: CORS Configuration**

```javascript
// Express.js backend
const cors = require('cors');
app.use(cors({
  origin: ['https://your-domain.com'],
  credentials: true
}));
```

**WARNING:** Mixed content (HTTPS page → HTTP API) will be blocked by browsers.

## Use Cases

| Use Case | Description |
|----------|-------------|
| [Video SDK BYOS (Bring Your Own Storage)](../general/use-cases/video-sdk-bring-your-own-storage.md) | Save recordings directly to your S3 bucket |

## BYOS (Bring Your Own Storage)

Video SDK feature - Zoom saves cloud recordings **directly** to your Amazon S3 bucket. No downloading required.

> **Official docs:** https://developers.zoom.us/docs/build/storage/

**Prerequisites:**
- Video SDK account with Cloud Recording add-on (Universal Credit includes this)
- AWS S3 bucket

**Authentication options:**
1. **AWS Access Key** - simpler setup
2. **Cross Account Access** - more secure (IAM role assumption)

**S3 path structure:**
```
Buckets/{bucketName}/cmr/byos/{YYYY}/{MM}/{DD}/{GUID}/cmr_byos/
```

**Key benefits:**
- Zero download bandwidth costs
- Direct storage during recording
- Config-only setup (no webhook/download code needed)

**Setup location:** Developer Portal → Account Settings → General → Communications Content Storage Location

See **[../general/use-cases/video-sdk-bring-your-own-storage.md](../general/use-cases/video-sdk-bring-your-own-storage.md)** for complete setup guide.

## Detailed References

### UI & Components
- **[references/ui-toolkit.md](references/ui-toolkit.md)** - Pre-built UI components (Web)
- **[references/triage-intake.md](references/triage-intake.md)** - What to ask first (turn vague reports into answers)
- **[references/session-lifecycle.md](references/session-lifecycle.md)** - Correct API ordering + event-driven rendering
- **[references/licensing-and-entitlements.md](references/licensing-and-entitlements.md)** - License/admin prerequisites
- **[references/token-contract-test-spec.md](references/token-contract-test-spec.md)** - Shared backend token contract and cross-platform smoke test

### Platform Guides
- **[references/authorization.md](references/authorization.md)** - Video SDK JWT generation
- **[web/SKILL.md](web/SKILL.md)** - Web Video SDK (JavaScript/TypeScript)
  - **[web/SKILL.md](web/SKILL.md)** - Complete documentation navigation
  - **[web/examples/react-hooks.md](web/examples/react-hooks.md)** - Official React hooks library
  - **[web/examples/framework-integrations.md](web/examples/framework-integrations.md)** - Next.js, Vue/Nuxt patterns
- **[react-native/SKILL.md](react-native/SKILL.md)** - React Native Video SDK (mobile wrapper, helper/event architecture)
  - **[react-native/SKILL.md](react-native/SKILL.md)** - React Native documentation navigation
  - **[react-native/examples/session-join-pattern.md](react-native/examples/session-join-pattern.md)** - Tokenized session join flow
- **[flutter/SKILL.md](flutter/SKILL.md)** - Flutter Video SDK (mobile wrapper, event-driven architecture)
  - **[flutter/SKILL.md](flutter/SKILL.md)** - Flutter documentation navigation
  - **[flutter/examples/session-join-pattern.md](flutter/examples/session-join-pattern.md)** - Tokenized session join flow
- **[android/SKILL.md](android/SKILL.md)** - Android Video SDK (native mobile custom UI, tokenized sessions)
- **[ios/SKILL.md](ios/SKILL.md)** - iOS Video SDK (native mobile custom UI, delegate-driven lifecycle)
- **[macos/SKILL.md](macos/SKILL.md)** - macOS Video SDK (desktop native apps, custom session windows)
- **[unity/SKILL.md](unity/SKILL.md)** - Unity Video SDK wrapper (game-engine integration, scene-driven UX)
- **[linux/SKILL.md](linux/SKILL.md)** - Linux Video SDK overview (C++ headless bots)
- **[linux/linux.md](linux/linux.md)** - Linux C++ SDK (headless bots, raw media capture/injection)
- **[linux/references/linux-reference.md](linux/references/linux-reference.md)** - Linux API Reference
- **[windows/SKILL.md](windows/SKILL.md)** - Windows C++ SDK (desktop applications, raw media capture/injection)
- **[windows/references/windows-reference.md](windows/references/windows-reference.md)** - Windows API Reference
- **[references/troubleshooting.md](references/troubleshooting.md)** - Common issues and solutions
- **[references/forum-top-questions.md](references/forum-top-questions.md)** - Common forum question patterns (what to cover)

## Sample Repositories

### Official (by Zoom)

| Type | Repository | Stars |
|------|------------|-------|
| Web | [videosdk-web-sample](https://github.com/zoom/videosdk-web-sample) | 137 |
| Web NPM | [videosdk-web](https://github.com/zoom/videosdk-web) | 56 |
| Auth | [videosdk-auth-endpoint-sample](https://github.com/zoom/videosdk-auth-endpoint-sample) | 23 |
| UI Toolkit Web | [videosdk-zoom-ui-toolkit-web](https://github.com/zoom/videosdk-zoom-ui-toolkit-web) | 17 |
| UI Toolkit React | [videosdk-zoom-ui-toolkit-react-sample](https://github.com/zoom/videosdk-zoom-ui-toolkit-react-sample) | 17 |
| Next.js | [videosdk-nextjs-quickstart](https://github.com/zoom/videosdk-nextjs-quickstart) | 16 |
| Telehealth | [VideoSDK-Web-Telehealth](https://github.com/zoom/VideoSDK-Web-Telehealth) | 11 |
| Linux | [videosdk-linux-raw-recording-sample](https://github.com/zoom/videosdk-linux-raw-recording-sample) | - |

**Full list**: See [general/references/community-repos.md](../general/references/community-repos.md)

## Resources

- **Official docs**: https://developers.zoom.us/docs/video-sdk/
- **Developer forum**: https://devforum.zoom.us/

## Environment Variables

- See [references/environment-variables.md](references/environment-variables.md) for standardized `.env` keys and where to find each value.

## Linux Operations

- [linux/RUNBOOK.md](linux/RUNBOOK.md) - Linux platform preflight and debugging checklist.
````

</details>
