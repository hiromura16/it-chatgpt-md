# 既知の制限とキルク

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/references/known-limitations.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/references/known-limitations.md`

# 既知の制限とキルク

一般的なゲッチャと開発者の遭遇制限。

## 記録制限

### 最小記録期間

**録画は3-5秒未満で保存されません。**

以下に適用される:
- クラウド録画
- SDKによるローカル録画

短時間でセッションをキャプチャする必要がある場合は、録画が少なくとも5秒間実行されていることを確認してください。

## API の制限

### レート制限

詳細は[レート制限](../../rest-api/references/rate-limits.md)を参照してください。

重要なポイント:
- 作成/更新のミーティングエンドポイントは **ヘビーデューティー** (制限限度)
- 応答ヘッダーは、残りのクォータを表示します
- 429エラーの指数関数的なバックオフを実行

### エラーコード 0

**列挙値 0 は、 SUCCESS を表します。失敗しません。**

SDK の enum 値は常にチェックします。
``````text
// 例:SDK会議
SDKERR_SUCCESS = 0  // 成功です!
SDKERR_UNKNOWN = 1  // これはエラーです
``````

エラー処理で 0 = エラーを想定しないでください。

## ビデオSDK Web制限

### ビデオレンダリングの性能

**参加者1人でなくても、全ての動画に対して1つのレンダリング制御を使う。**

複数のレンダーは、重度に性能を低下させます。[映像SDK Web](../../video-sdk/web/references/web.md)を参照してください。

### SharedArrayBuffer

一部の機能は、SharedArrayBufferヘッダーが必要です。
``````text
クロスオリジン・オーナイザー・ポリー: 同じオリジン
クロスオリジンエンブレッドダー - ポーシー: 必須
``````

v1.11.2 の通り、基本的な機能が選択的です。

## SDK のシグネチャーリミネーション

### 最小トークンの有効性

Zoomは必要です `exp - iat >= 2 hours` .

**回避策:** 過去に`iat`セットをセットする:
``````text
const iat = Math.floor(Date.now() / 1000) - 7200; // 2日前
const exp = Math.floor(Date.now() / 1000) + 10;   // これから10秒
``````

これにより、妥当性要件を満たす間に、短命のトークンが提供されます。

## SDKのダウンロード

### 市場投入印 必須

SDK とビデオ SDK のミーティング(Web npm パッケージを除く)は、サインイン後、[マーケットプレイス](https://marketplace.zoom.us/) からダウンロードする必要があります。

ネイティブプラットフォーム用のパブリックパッケージマネージャでは使用できません。

## プラットフォーム仕様

### iOS

- カメラ/マイクのタイトルが必要です
- 背景の音声は特別な構成を要求します

### アンドロイド

- カメラ/マイクのランタイム許可が必要です
- ProGuard ルールは必要になる場合があります

### リリース

- ヘッドレス操作には、X 仮想フレームバッファ(Xvfb)が必要です。
- 他社プラットフォームと比較してUIのカスタマイズを制限

## 参考資料

- **開発者フォーラム** : https://devforum.zoom.us/ (既知の問題の調査)
- **サポート**: https://devsupport.zoom.us/

---

<details>
<summary>原文を開く</summary>

````text
# Known Limitations & Quirks

Common gotchas and limitations developers encounter.

## Recording Limitations

### Minimum Recording Duration

**Recordings shorter than 3-5 seconds will NOT be saved.**

This applies to:
- Cloud recordings
- Local recordings via SDK

If you need to capture very short sessions, ensure the recording runs for at least 5 seconds.

## API Limitations

### Rate Limits

See [Rate Limits](../../rest-api/references/rate-limits.md) for detailed information.

Key points:
- Create/update meeting endpoints are **Heavy** (stricter limits)
- Response headers show remaining quota
- Implement exponential backoff for 429 errors

### Error Code 0

**The enum value 0 often represents SUCCESS, not failure.**

Always check the SDK enum values:
```cpp
// Example: Meeting SDK
SDKERR_SUCCESS = 0  // This is success!
SDKERR_UNKNOWN = 1  // This is an error
```

Don't assume 0 = error in your error handling.

## Video SDK Web Limitations

### Video Rendering Performance

**Use ONE rendering control for all videos, not one per participant.**

Multiple rendering controls severely degrade performance. See [Video SDK Web](../../video-sdk/web/references/web.md#video-rendering-best-practices).

### SharedArrayBuffer

Some features require SharedArrayBuffer headers:
```
Cross-Origin-Opener-Policy: same-origin
Cross-Origin-Embedder-Policy: require-corp
```

As of v1.11.2, this is elective for basic functionality.

## SDK Signature Limitations

### Minimum Token Validity

Zoom may require `exp - iat >= 2 hours`.

**Workaround:** Set `iat` in the past:
```javascript
const iat = Math.floor(Date.now() / 1000) - 7200; // 2 hours ago
const exp = Math.floor(Date.now() / 1000) + 10;   // 10 seconds from now
```

This gives you a short-lived token while satisfying the validity requirement.

## SDK Download

### Marketplace Sign-in Required

Meeting SDK and Video SDK (except Web npm packages) must be downloaded from [Marketplace](https://marketplace.zoom.us/) after signing in.

They are not available on public package managers for native platforms.

## Platform-Specific

### iOS

- Requires camera/microphone entitlements
- Background audio requires special configuration

### Android

- Requires runtime permissions for camera/mic
- ProGuard rules may be needed

### Linux

- Headless operation requires X virtual framebuffer (Xvfb) for some features
- Limited UI customization compared to other platforms

## Resources

- **Developer forum**: https://devforum.zoom.us/ (search for known issues)
- **Support**: https://devsupport.zoom.us/
````

</details>
