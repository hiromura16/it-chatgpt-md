# Zoom会議SDK Web用SharedArrayBuffer

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/concepts/sharedarraybuffer.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/concepts/sharedarraybuffer.md`

# Zoom会議SDK Web用SharedArrayBuffer

SharedArrayBuffer(SAB)は、共有メモリをJavaScriptで有効化し、WebAssemblyベースの機能のパフォーマンスを大幅に向上させるWeb APIです。ZoomはSharedArrayBufferを使用して高度な機能を出力します。

## なぜ共有アレイバッファマター

**共有ArrayBufferが必要な機能:**
- 720p ビデオ送信 (HD)
- ウェビナー参加者のための1080pビデオ
- ギャラリービュー(最大25動画)
- バーチャル背景
- 背景騒音抑制
- タブオーディオ(Chrome/Edge)をシェアする

**共有なしArrayBuffer:**
- 規格定義に限られるビデオ
- 参加者の少ないギャラリービューが表示される
- 仮想背景が利用できなくなった
- 一部の性能は劣化する

> **注意:** : 基本的な会議機能やWebRTCでは、SharedArrayBufferは不要です。SDKは使用せず、限られた機能で動作します。

## SharedArrayBufferを有効にする方法

SharedArrayBuffer は **クロスオリジン分離** が必要です。サーバーを構成して特定の HTTP ヘッダを送信する必要があります。

### 方法の簡単な比較

| メソッド | 種類 | 顧客用ヘッダー 必須 | 最もよいのための |
|--------|------|------------------------|----------|
| **クロスオリジン分離** | パーマ | はい | 産品展示 |
| **クレデンシャルレスヘッダ** | パーマ | はい | サードパーティコンテンツ制作 |
| **文書・分離・ポリシー** | パーマ | はい | クロム/エッジ 137+ iframes |
| **サービスワーカー** | パーマ | いいえ | GitHub ページ、静的ホスト |
| **クロム起源の試験** | スタッフ | いいえ | 試験のみ(3ヶ月ごとに更新) |

## 実装方法

### 方法1:クロスオリジン分離(推奨)

これらのヘッダーをサーバーからすべてのレスポンスに追加します。

``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

**プロモーション** : 業界標準、全てのブラウザで動作します。
**コンサルティング** : CORS ヘッダーなしでサードパーティの iframes/content を破棄

### 方法2:無事ヘッダー

``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー:クレデンシャルレス
``````

**プロモーション** : サードパーティのコンテンツと互換性のある
**コンサルティング** : 同じブラウザがメソッド1と同じサポート

### 方法3:文書分離ポリシー(Chrome/Edge 137+)

``````text
文書分離ポリシー: isolate-and-require-corp
# OR
文書分離ポリシー:隔離および資格のない
``````

**プロモーション** : サードパーティのiframe、ビデオ、支払いゲートウェイを埋め込むことができます
**コンサルティング** : クロム/エッジ137+のみ(デスクトップ)

### 方法4:サービスワーカー(サーバーヘッダなし)

カスタムヘッダー(GitHub Pages)を許可しないプラットフォームの場合:

1. プロジェクトに[coi-serviceworker](https://github.com/gzuidhof/coi-serviceworker)を追加:

``````text
<!-- Add before any other scripts -->
<script src="coi-serviceworker.js"></script>
``````

2. ルートディレクトリに `coi-serviceworker.js` を配置する

**プロモーション** : ヘッダー制御なしで静的ホスティングで動作する
**コンサルティング** : わずかなオーバーヘッドを追加し、サービスワーカーのサポートが必要です

### 方法5:クロム起源の試験(暫定的)

1. に登録する [クロム起源の試験](https://developer.chrome.com/origintrials/#/trials/active)
2. メタタグをページに追加します。

``````text
<meta http-equiv="origin-trial" content="YOUR_TOKEN_HERE" />
``````

**プロモーション** : サーバー変更のない迅速なテスト
**コンサルティング** 3ヶ月ごとに更新しなければならない、

## プラットフォーム固有の構成

### プロフィール

**Next.js(next.config.js):**
``````text
module.exports = {
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'Cross-Origin-Opener-Policy',
            value: 'same-origin',
          },
          {
            key: 'Cross-Origin-Embedder-Policy',
            value: 'require-corp',
          },
        ],
      },
    ];
  },
};
``````

**非Next.js(vercel.json):**
``````text
{
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "Cross-Origin-Opener-Policy", "value": "same-origin" },
        { "key": "Cross-Origin-Embedder-Policy", "value": "require-corp" }
      ]
    }
  ]
}
``````

### Netlify(_headersファイル)

公開ディレクトリで`_headers`を作成します。

``````text
/*
  クロスオリジン・オーナイザー・ポリー: 同じオリジン
  クロスオリジンエンブレッドダー - ポーシー: 必須
``````

### AWSクラウドフロント

CloudFront 応答ヘッダーポリシーを使用する:

1. CloudFront > ポリシー > レスポンスヘッダーに移動
2. カスタムポリシーを作成します。
   - `Cross-Origin-Opener-Policy: same-origin`
   - `Cross-Origin-Embedder-Policy: require-corp`
3. 配信への添付

### Googleアプリエンジン(app.yaml)

``````text
handlers:
  - url: /.*
    static_files: index.html
    upload: index.html
    http_headers:
      Cross-Origin-Opener-Policy: same-origin
      Cross-Origin-Embedder-Policy: require-corp
``````

### nginxの

``````text
server {
    location / {
        add_header Cross-Origin-Opener-Policy "same-origin" always;
        add_header Cross-Origin-Embedder-Policy "require-corp" always;
        # 他は構成します
    }
}
``````

### Apache (.htaccess) の

``````text
<IfModule mod_headers.c>
    Header set Cross-Origin-Opener-Policy "same-origin"
    Header set Cross-Origin-Embedder-Policy "require-corp"
</IfModule>
``````

### Express.js

``````text
app.use((req, res, next) => {
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
  res.setHeader('Cross-Origin-Embedder-Policy', 'require-corp');
  next();
});
``````

### GitHub ページ

GitHub ページはカスタムヘッダーをサポートしていません。**サービスワーカー方法** を使用します。

1. 資料ダウンロード [共同サービスワーカー.js](https://github.com/gzuidhof/coi-serviceworker)
2. リポジトリのルートに置く
3. 他のスクリプトの前にHTMLに追加します。

``````text
<script src="coi-serviceworker.js"></script>
``````

## SharedArrayBuffer が有効になっていることを確認します。

### ブラウザコンソールで

``````text
// SharedArrayBufferが利用可能かどうかをチェックする
console.log('SharedArrayBuffer:', typeof SharedArrayBuffer === 'function');

// 交差オリジン分離をチェック
console.log('Cross-Origin Isolated:', window.crossOriginIsolated);
``````

### 申請書の提出

``````text
// ZoomSDKの初期化前
if (typeof SharedArrayBuffer !== 'function') {
  console.warn('SharedArrayBuffer not available. HD features will be limited.');
  console.warn('Enable COOP/COEP headers on your server.');
}

// 分離状況の確認
if (!window.crossOriginIsolated) {
  console.warn('Page is not cross-origin isolated.');
}
``````

### ZoomSDKの使用

``````text
// Client View - ヘッダーなしで開発のために disableCORP を使用する
ZoomMtg.init({
  disableCORP: !window.crossOriginIsolated,
  // ... その他のオプション
});
``````

## 問題への対処

### 「SharedArrayBuffer は定義されていません」

**原因** : ヘッダーの設定がされていないか、ブラウザがクロスオリジン分離をサポートしていません。

**修正方法**:
1. ヘッダーが送信されることを確認します(DevToolsのネットワークタブをチェック)
2. すべてのレスポンスでヘッダーがすべてあることを確認します(HTMLのみではありません)
3. CDN/proxy からヘッダを競合するチェック

### 第三者コンテンツブロック

**原因** : `require-corp` CORSヘッダなしでリソースをブロックします。

**修正方法**:
1. 代わりに`credentialless`を使用してください。 `require-corp`
2. または、外部リソースに`crossorigin="anonymous"`を追加してください。
``````text
   <img src="https://example.com/image.jpg" crossorigin="anonymous">
``````

### 業務委託者 作業員 作業

**原因** : サービスのワーカーが登録されていないか、ルートでない場合。

**修正方法**:
1. ルートディレクトリにある`coi-serviceworker.js`を確認してください
2. DevTools > Application > Service Workers にサービスワーカーが登録されていることを確認します。
3. ハードディスクのバックアップ(Ctrl+Shift+R)

### ヘッダープレゼントが、SABはまだ利用できません

**原因** : 可視Chrome &lt;92 または他のブラウザの制限。

**修正方法**:
1. ブラウザを最新バージョンに更新
2. シークレットで閲覧する場合(一部拡張機能が干渉する可能性がある)
3. COOPとCOEPのヘッダーの両方が現在あることを確認します。

## ブラウザ共有ArrayBufferのサポート

| ブラウザ | バージョン | 補足 |
|---------|---------|-------|
| クロム染料 | 92+ | COOP/COEP によるフルサポート |
| エッジ | 92+ | COOP/COEP によるフルサポート |
| フィリッシュ | 79+ | COOP/COEP によるフルサポート |
| サファリ | 15.2+ | COOP/COEP によるフルサポート |
| iOSのサファリ | 15.2+ | COOP/COEP によるフルサポート |
| アンドロイドクローム | 92+ | COOP/COEP によるフルサポート |

## 補足資料

- [なぜ強力な機能のために「クロスオリジン分離」が必要なのか](https://web.dev/articles/why-coop-coep)
- [ウェブサイト「クロスオリジン分離」を作る](https://web.dev/articles/coop-coep)
- [GitHub でサービスワーカー](https://github.com/gzuidhof/coi-serviceworker)
- [文書分離・政策の解説](https://github.com/nickreese/nickreese.github.io/tree/main/document-isolation-policy)

---

<details>
<summary>原文を開く</summary>

````text
# SharedArrayBuffer for Zoom Meeting SDK Web

SharedArrayBuffer (SAB) is a web API that enables shared memory in JavaScript, significantly improving performance for WebAssembly-based features. Zoom uses SharedArrayBuffer to power advanced features.

## Why SharedArrayBuffer Matters

**Features that REQUIRE SharedArrayBuffer:**
- 720p video sending (HD)
- 1080p video for webinar attendees
- Gallery view (up to 25 videos)
- Virtual backgrounds
- Background noise suppression
- Share tab audio (Chrome/Edge)

**Without SharedArrayBuffer:**
- Video limited to standard definition
- Gallery view may show fewer participants
- Virtual backgrounds unavailable
- Some performance features degraded

> **Note**: SharedArrayBuffer is NOT required for basic meeting functionality or WebRTC. The SDK will work without it, but with limited features.

## How to Enable SharedArrayBuffer

SharedArrayBuffer requires **Cross-Origin Isolation**. You must configure your server to send specific HTTP headers.

### Quick Comparison of Methods

| Method | Type | Custom Headers Required | Best For |
|--------|------|------------------------|----------|
| **Cross-Origin Isolation** | Permanent | Yes | Production |
| **Credentialless Headers** | Permanent | Yes | Production with 3rd-party content |
| **Document-Isolation-Policy** | Permanent | Yes | Chrome/Edge 137+ with iframes |
| **Service Workers** | Permanent | No | GitHub Pages, static hosts |
| **Chrome Origin Trials** | Temporary | No | Testing only (renew every 3 months) |

## Implementation Methods

### Method 1: Cross-Origin Isolation (Recommended)

Add these headers to ALL responses from your server:

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

**Pros**: Industry standard, works across all browsers
**Cons**: May break third-party iframes/content without CORS headers

### Method 2: Credentialless Headers

```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: credentialless
```

**Pros**: More compatible with third-party content
**Cons**: Same browser support as Method 1

### Method 3: Document-Isolation-Policy (Chrome/Edge 137+)

```
Document-Isolation-Policy: isolate-and-require-corp
# OR
Document-Isolation-Policy: isolate-and-credentialless
```

**Pros**: Allows embedding third-party iframes, videos, payment gateways
**Cons**: Chrome/Edge 137+ only (desktop)

### Method 4: Service Worker (No Server Headers)

For platforms that don't allow custom headers (GitHub Pages):

1. Add [coi-serviceworker](https://github.com/gzuidhof/coi-serviceworker) to your project:

```html
<!-- Add before any other scripts -->
<script src="coi-serviceworker.js"></script>
```

2. Place `coi-serviceworker.js` in your root directory

**Pros**: Works on static hosting without header control
**Cons**: Adds slight overhead, requires service worker support

### Method 5: Chrome Origin Trials (Temporary)

1. Register at [Chrome Origin Trials](https://developer.chrome.com/origintrials/#/trials/active)
2. Add meta tag to your page:

```html
<meta http-equiv="origin-trial" content="YOUR_TOKEN_HERE" />
```

**Pros**: Quick testing without server changes
**Cons**: Must renew every 3 months, will be deprecated

## Platform-Specific Configuration

### Vercel

**Next.js (next.config.js):**
```javascript
module.exports = {
  async headers() {
    return [
      {
        source: '/(.*)',
        headers: [
          {
            key: 'Cross-Origin-Opener-Policy',
            value: 'same-origin',
          },
          {
            key: 'Cross-Origin-Embedder-Policy',
            value: 'require-corp',
          },
        ],
      },
    ];
  },
};
```

**Non-Next.js (vercel.json):**
```json
{
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        { "key": "Cross-Origin-Opener-Policy", "value": "same-origin" },
        { "key": "Cross-Origin-Embedder-Policy", "value": "require-corp" }
      ]
    }
  ]
}
```

### Netlify (_headers file)

Create `_headers` in your publish directory:

```
/*
  Cross-Origin-Opener-Policy: same-origin
  Cross-Origin-Embedder-Policy: require-corp
```

### AWS CloudFront

Use CloudFront Response Headers Policy:

1. Go to CloudFront > Policies > Response headers
2. Create custom policy with:
   - `Cross-Origin-Opener-Policy: same-origin`
   - `Cross-Origin-Embedder-Policy: require-corp`
3. Attach to your distribution

### Google App Engine (app.yaml)

```yaml
handlers:
  - url: /.*
    static_files: index.html
    upload: index.html
    http_headers:
      Cross-Origin-Opener-Policy: same-origin
      Cross-Origin-Embedder-Policy: require-corp
```

### nginx

```nginx
server {
    location / {
        add_header Cross-Origin-Opener-Policy "same-origin" always;
        add_header Cross-Origin-Embedder-Policy "require-corp" always;
        # ... other config
    }
}
```

### Apache (.htaccess)

```apache
<IfModule mod_headers.c>
    Header set Cross-Origin-Opener-Policy "same-origin"
    Header set Cross-Origin-Embedder-Policy "require-corp"
</IfModule>
```

### Express.js

```javascript
app.use((req, res, next) => {
  res.setHeader('Cross-Origin-Opener-Policy', 'same-origin');
  res.setHeader('Cross-Origin-Embedder-Policy', 'require-corp');
  next();
});
```

### GitHub Pages

GitHub Pages doesn't support custom headers. Use the **Service Worker method**:

1. Download [coi-serviceworker.js](https://github.com/gzuidhof/coi-serviceworker)
2. Place in repository root
3. Add to your HTML before other scripts:

```html
<script src="coi-serviceworker.js"></script>
```

## Verify SharedArrayBuffer is Enabled

### In Browser Console

```javascript
// Check if SharedArrayBuffer is available
console.log('SharedArrayBuffer:', typeof SharedArrayBuffer === 'function');

// Check cross-origin isolation
console.log('Cross-Origin Isolated:', window.crossOriginIsolated);
```

### In Your Application

```javascript
// Before initializing Zoom SDK
if (typeof SharedArrayBuffer !== 'function') {
  console.warn('SharedArrayBuffer not available. HD features will be limited.');
  console.warn('Enable COOP/COEP headers on your server.');
}

// Check isolation status
if (!window.crossOriginIsolated) {
  console.warn('Page is not cross-origin isolated.');
}
```

### Using Zoom SDK

```javascript
// Client View - use disableCORP for development without headers
ZoomMtg.init({
  disableCORP: !window.crossOriginIsolated,
  // ... other options
});
```

## Troubleshooting

### "SharedArrayBuffer is not defined"

**Cause**: Headers not configured or browser doesn't support cross-origin isolation.

**Fix**:
1. Verify headers are being sent (check Network tab in DevTools)
2. Ensure headers are on ALL responses (not just HTML)
3. Check for conflicting headers from CDN/proxy

### Third-Party Content Blocked

**Cause**: `require-corp` blocks resources without CORS headers.

**Fix**:
1. Use `credentialless` instead of `require-corp`
2. Or add `crossorigin="anonymous"` to external resources:
   ```html
   <img src="https://example.com/image.jpg" crossorigin="anonymous">
   ```

### Service Worker Not Working

**Cause**: Service worker not registered or not at root.

**Fix**:
1. Ensure `coi-serviceworker.js` is in the root directory
2. Check service worker is registered in DevTools > Application > Service Workers
3. Try hard refresh (Ctrl+Shift+R)

### Headers Present but SAB Still Unavailable

**Cause**: Possibly Chrome < 92 or other browser limitations.

**Fix**:
1. Update browser to latest version
2. Check if browsing in incognito (some extensions can interfere)
3. Verify both COOP and COEP headers are present

## Browser Support for SharedArrayBuffer

| Browser | Version | Notes |
|---------|---------|-------|
| Chrome | 92+ | Full support with COOP/COEP |
| Edge | 92+ | Full support with COOP/COEP |
| Firefox | 79+ | Full support with COOP/COEP |
| Safari | 15.2+ | Full support with COOP/COEP |
| iOS Safari | 15.2+ | Full support with COOP/COEP |
| Android Chrome | 92+ | Full support with COOP/COEP |

## Additional Resources

- [Why you need "cross-origin isolated" for powerful features](https://web.dev/articles/why-coop-coep)
- [Making your website "cross-origin isolated"](https://web.dev/articles/coop-coep)
- [coi-serviceworker GitHub](https://github.com/gzuidhof/coi-serviceworker)
- [Document-Isolation-Policy explainer](https://github.com/nickreese/nickreese.github.io/tree/main/document-isolation-policy)
````

</details>
