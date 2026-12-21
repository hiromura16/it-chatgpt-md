# バーチャルエージェント5分ランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/RUNBOOK.md`

# バーチャルエージェント5分ランブック

## 1. 資格・製品アクセス

- 仮想エージェントのライセンスが有効であることを確認します。
- キャンペーンやエントリーIDの確認、公開
- APIキーと環境(`us01`または`eu01`)が正しいことを確認します。

## 2. ブラウザまたはWebViewの対応

- CSP は、Zoom SDK スクリプト、Websocket、メディア、および wasm の実行を可能にします。
- ブロック/プロキシが除去されていないことを検証します。 `zcc-sdk.js` .
- WebView では、JavaScript が有効になっているか確認します。

## 3. ライフサイクルの発注

- SDKスクリプトをロードします。
- 待ち時間 `zoomCampaignSdk:ready` or `waitForReady()`
- イベントハンドラを登録する。
- お電話`open()`/`show()`は、お読みのちのみ。

## 4. ネイティブブリッジ(Android/iOS)

- 準備は`window.zoomCampaignSdk.native`を注入します。
- ワイヤー `exitHandler` , `commonHandler` , `support_handoff` コールバック.
- URLポリシー(`target="_blank"`、`window.open`)を検証します。

## 5. ドリフトチェック

- 有効なドキュメント名付け ( `Virtual Agent` ) と標本名付け ( `Virtual Assistant` / `LiveSDK` ).
- 処理 `openURL` コマンドパスをレガシー/非推奨として、DOMリンクまたは `window.open` 優先します。

---

<details>
<summary>原文を開く</summary>

````text
# Virtual Agent 5-Minute Runbook

## 1. Credentials and Product Access

- Confirm Virtual Agent license is active.
- Confirm campaign or entry ID exists and is published.
- Confirm API key and environment (`us01` or `eu01`) are correct.

## 2. Browser or WebView Readiness

- Verify CSP allows Zoom SDK script, websocket, media, and wasm execution.
- Verify no blocker/proxy is stripping `zcc-sdk.js`.
- For WebView, verify JavaScript is enabled.

## 3. Lifecycle Order

- Load SDK script.
- Wait for `zoomCampaignSdk:ready` or `waitForReady()`.
- Register event handlers.
- Call `open()` / `show()` only after readiness.

## 4. Native Bridge (Android/iOS)

- Inject `window.zoomCampaignSdk.native` on readiness.
- Wire `exitHandler`, `commonHandler`, and `support_handoff` callbacks.
- Verify URL policy (`target="_blank"`, `window.open`) is implemented.

## 5. Drift Check

- Validate docs naming (`Virtual Agent`) vs sample naming (`Virtual Assistant` / `LiveSDK`).
- Treat `openURL` command path as legacy/deprecated and prefer DOM links or `window.open`.
````

</details>
