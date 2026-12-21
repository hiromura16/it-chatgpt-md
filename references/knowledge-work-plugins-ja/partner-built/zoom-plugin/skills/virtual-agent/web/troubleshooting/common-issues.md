# Web共通課題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/web/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/web/troubleshooting/common-issues.md`

# Web共通課題

## `window.zoomCampaignSdk` 未定義

- スクリプト URL が到達可能でブロックされていないことを確認します。
- メソッド呼び出しの前に、初期化が完了したことを確認します。

## CSPブロックSDK

- Zoom SDK で必要な CSP ディレクティブを script/connect/media/font/image に追加します。
- ブラウザコンソールで、ワームやWebsocketポリシーエラーが開くように再テストします。

## キャンペーントリガーなし

- ルールやページ条件をターゲットとするキャンペーンを有効にします。
- ネットワークコールとコンフィグ/スタイルの応答を調べます。

## サードパーティリンク行動

- 起動時に fragile `defer` スクリプトの動作は外部リンクをトリガーします。
- プリファーの明示的な処理のための `target="_blank"` とりあえず `window.open` フロー

---

<details>
<summary>原文を開く</summary>

````text
# Web Common Issues

## `window.zoomCampaignSdk` Is Undefined

- Confirm script URL is reachable and not blocked.
- Confirm initialization completed before method calls.

## CSP Blocks SDK

- Add CSP directives for script/connect/media/font/image paths required by Zoom SDK.
- Re-test with browser console open for wasm or websocket policy errors.

## Campaign Not Triggering

- Validate campaign targeting rules and page conditions.
- Inspect network calls and config/style responses.

## Third-Party Link Behavior

- Avoid fragile `defer` script behavior when startup triggers external links.
- Prefer explicit handling for `target="_blank"` and `window.open` flows.
````

</details>
