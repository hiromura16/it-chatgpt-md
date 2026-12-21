# Androidの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/android/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/android/troubleshooting/common-issues.md`

# Androidの一般的な問題

## 橋コールバックは火を燃やさない

- ページの読み込みとSDKの読み込み後にJSブリッジインジェクションが実行されていることを確認してください。
- `addJavascriptInterface` の名前が注入されたハンドラ名にマッチすることを確認します。

## リンクは間違ったコンテキストで開きます

- `shouldOverrideUrlLoading` と複数のウィンドウの動作の両方を実装します。
- 区別 `_self` と `_blank` 明示的にパス.

## 廃止予定 `openURL` パス

- 第一次流れとして `{"cmd":"openURL"...}` に依存しない。
- 優先アンカーまたは `window.open`プラスのネイティブインターセプションポリシー。

## キャンペーンは、Web上で動作しますが、モバイルではなく

- モバイルをターゲットとするキャンペーンを確認します。
- WebView ビルドで使用している API キー/env のペアを検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Android Common Issues

## Bridge Callback Never Fires

- Ensure JS bridge injection runs after page load and SDK readiness.
- Ensure `addJavascriptInterface` names match injected handler names.

## Link Opens in Wrong Context

- Implement both `shouldOverrideUrlLoading` and multi-window behavior.
- Distinguish `_self` and `_blank` paths explicitly.

## Deprecated `openURL` Path

- Avoid relying on `{"cmd":"openURL"...}` as primary flow.
- Prefer anchor or `window.open` plus native interception policy.

## Campaign Works on Web but Not Mobile

- Verify campaign targeting includes mobile.
- Verify same API key/env pair used in WebView build.
````

</details>
