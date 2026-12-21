# iOSの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/ios/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/ios/troubleshooting/common-issues.md`

# iOSの一般的な問題

## メッセージハンドラはトリガーしません

- 確認 `WKUserScript` ページの読み込み前に、ハンドラを登録します。
- ハンドラ名を正確に一致させる JS 参照。

## URL 未予想外に開く

- 明示的にブランチ `decidePolicyForNavigationAction` .
- ハンドル `_blank`/ `window.open` は別々のケースとしてパスします。

## 廃止予定 `openURL` コマンドのドリフト

- コマンドベースのオープンURLをフォールバックとして扱う。
- プレパー DOM リンクと `window.open` デリゲート主導のルーティングで。

## ファイルのダウンロードの一貫性

- WKWebView 経由での動作をダウンロードするには、iOS 14.5+ サポートパスが必要です。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Common Issues

## Message Handlers Not Triggering

- Ensure `WKUserScript` and handlers are registered before page load.
- Verify handler names exactly match injected JS references.

## URL Opens Unexpectedly

- Explicitly branch in `decidePolicyForNavigationAction`.
- Handle `_blank`/`window.open` paths as separate cases.

## Deprecated `openURL` Command Drift

- Treat command-based open URL as fallback.
- Prefer DOM links and `window.open` with delegate-driven routing.

## File Download Inconsistency

- Download behavior via WKWebView requires iOS 14.5+ support paths.
````

</details>
