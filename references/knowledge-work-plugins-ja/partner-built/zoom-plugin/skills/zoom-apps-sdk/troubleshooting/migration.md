# SDKバージョンの移行

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/migration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/zoom-apps-sdk/troubleshooting/migration.md`

# SDKバージョンの移行

@zoom/appssdk のバージョンアップや、非推奨処理に関する注意点

## 現在のバージョン

**推奨:** `@zoom/appssdk` v0.16.26+ (安定的)

``````text
{
  "dependencies": {
    "@zoom/appssdk": "^0.16.26"
  }
}
``````

## バージョンピニング戦略

| 戦略 | package.json | リスク | いつ使うか |
|----------|-------------|------|----------|
| **エクスチェンジ** | `"0.16.26"` | 最安値 | プロダクションアプリ、重要な安定性 |
| **パッチ** | `"~0.16.26"` | 低いです | ほとんどのアプリ |
| **マイナー** | `"^0.16.26"` | メディス | アクティブ開発 |

## RuntimeでAPIの可用性をチェックする

すべてのZoomクライアントバージョンでは、すべてのAPIが利用できません。 常にチェックします。

``````text
const { supportedApis } = await zoomSdk.getSupportedJsApis();

// API を使用する前にチェック
if (supportedApis.includes('authorize')) {
  // セキュアなOAuthを使用する
  await zoomSdk.authorize({...});
} else {
  // ウェブリダイレクトに戻って落ちる OAuth
  window.location.href = '/install';
}
``````

チェックも `unsupportedApis` アフター `config()` :

``````text
const config = await zoomSdk.config({
  capabilities: ['authorize', 'getMeetingContext', 'newFeature'],
  version: '0.16'
});

if (config.unsupportedApis.includes('newFeature')) {
  console.log('newFeature not available in this client version');
  // グレースフル・デグラデーション
}
``````

## Config バージョンパラメーター

とりあえず `version` パラメータの `config()` どの SDK API のバージョンが期待しているかを示します。

``````text
await zoomSdk.config({
  capabilities: [...],
  version: '0.16'  // API バージョン、NPM パッケージバージョンではなく
});
``````

これにより、Zoomは後方互換性を維持するのに役立ちます。最新のサポートされているバージョンを使用してください。

## App SDK のバージョンのサンプル

正式サンプルリポジトリのステータス:

| リポジトリ | SDKバージョン | 状態 | 補足 |
|-----------|-------------|--------|-------|
| zoomapps-sample-js | ^0.16.26 | 流れの | 最高の参照 |
| zoomapps-advancedsample-react | 0.16.0 | アウトダッド | おすすめ作品のアップデート |
| zoomapps-customlayout-js | ^0.16.8 | アウトダッド | レイヤー API は異なる可能性があります。 |
| zoomapps-texteditor-vuejs | ^0.16.7 | アウトダッド | Y.jsパターンは有効 |
| zoomapps-serverless-vuejs | ^0.16.21 | わずかに古い | 火ベースのパターンは有効です |

## 減価償却パターン

Zoomは通常、APIを徐々に非推奨化します。
1. ドキュメントで非推奨のAPI
2. `unsupportedApis` 新規顧客にて返送開始
3. API は、将来のクライアントバージョンで動作を停止します。

**最高の練習:** スタートアップでチェック `getSupportedJsApis()` を行い、フォールバックを実行します。

## 移行チェックリスト

SDKバージョンのアップグレード時:

- [ ] 更新情報 `@zoom/appssdk` パッケージ.json
- [ ] 実行する `npm install`
- [ ] 変更を破棄するための変更履歴をチェック
- [ ] Zoomクライアントのすべての機能をテストする
- [ ] Verify `getSupportedJsApis()` には、API が含まれている
- [ ] 会議と主要なクライアントのコンテキストの両方でテスト
- [ ] ブラウザプレビューフォールバックがまだ機能するテスト
- [ ] 更新情報 `version` パラメータの `config()` 必要であれば

## 参考資料

- **NPMパッケージ**: https://www.npmjs.com/package/@zoom/appssdk
- **変更履歴**: https://github.com/zoom/appssdk/releases

---

<details>
<summary>原文を開く</summary>

````text
# SDK Version Migration

Notes on upgrading @zoom/appssdk versions and handling deprecations.

## Current Version

**Recommended:** `@zoom/appssdk` v0.16.26+ (latest stable)

```json
{
  "dependencies": {
    "@zoom/appssdk": "^0.16.26"
  }
}
```

## Version Pinning Strategy

| Strategy | package.json | Risk | Use When |
|----------|-------------|------|----------|
| **Exact** | `"0.16.26"` | Lowest | Production apps, critical stability |
| **Patch** | `"~0.16.26"` | Low | Most apps |
| **Minor** | `"^0.16.26"` | Medium | Active development |

## Checking API Availability at Runtime

Not all APIs are available in all Zoom client versions. Always check:

```javascript
const { supportedApis } = await zoomSdk.getSupportedJsApis();

// Check before using an API
if (supportedApis.includes('authorize')) {
  // Safe to use In-Client OAuth
  await zoomSdk.authorize({...});
} else {
  // Fall back to web redirect OAuth
  window.location.href = '/install';
}
```

Also check `unsupportedApis` after `config()`:

```javascript
const config = await zoomSdk.config({
  capabilities: ['authorize', 'getMeetingContext', 'newFeature'],
  version: '0.16'
});

if (config.unsupportedApis.includes('newFeature')) {
  console.log('newFeature not available in this client version');
  // Graceful degradation
}
```

## Config Version Parameter

The `version` parameter in `config()` indicates which SDK API version you expect:

```javascript
await zoomSdk.config({
  capabilities: [...],
  version: '0.16'  // API version, not NPM package version
});
```

This helps Zoom maintain backward compatibility. Use the latest supported version.

## Sample App SDK Versions

Status of official sample repositories:

| Repository | SDK Version | Status | Notes |
|-----------|-------------|--------|-------|
| zoomapps-sample-js | ^0.16.26 | Current | Best reference |
| zoomapps-advancedsample-react | 0.16.0 | Outdated | Works but update recommended |
| zoomapps-customlayout-js | ^0.16.8 | Outdated | Layers API may differ |
| zoomapps-texteditor-vuejs | ^0.16.7 | Outdated | Y.js pattern still valid |
| zoomapps-serverless-vuejs | ^0.16.21 | Slightly outdated | Firebase pattern still valid |

## Deprecation Pattern

Zoom typically deprecates APIs gradually:
1. API marked deprecated in docs
2. `unsupportedApis` starts returning it in newer clients
3. API stops working in future client versions

**Best practice:** Check `getSupportedJsApis()` at startup and implement fallbacks.

## Migration Checklist

When upgrading SDK version:

- [ ] Update `@zoom/appssdk` in package.json
- [ ] Run `npm install`
- [ ] Check changelog for breaking changes
- [ ] Test all capabilities in Zoom client
- [ ] Verify `getSupportedJsApis()` includes your APIs
- [ ] Test in both meeting and main client contexts
- [ ] Test browser preview fallback still works
- [ ] Update `version` parameter in `config()` if needed

## Resources

- **NPM package**: https://www.npmjs.com/package/@zoom/appssdk
- **Changelog**: https://github.com/zoom/appssdk/releases
````

</details>
