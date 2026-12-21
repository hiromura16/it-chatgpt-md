# iOS WKWebView のライフサイクル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/ios/concepts/webview-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/ios/concepts/webview-lifecycle.md`

# iOS WKWebView のライフサイクル

1. 作成します。 `WKWebViewConfiguration` と `WKUserContentController` .
2. コンテキストインジェクションとブリッジハンドラ用のユーザースクリプトを追加します。
3. ナビゲーションの前にメッセージハンドラを登録します。
4. キャンペーンURLでWebviewコントローラーをプッシュ/出力します。
5. プロセスコールバック `userContentController:didReceiveScriptMessage:`
6. WKNavigation の経路ナビゲーションと外部リンクはコールバックを解除します。
7. 涙を下すときにメッセージのハンドルを削除します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS WKWebView Lifecycle

1. Create `WKWebViewConfiguration` and `WKUserContentController`.
2. Add user scripts for context injection and bridge handlers.
3. Register message handlers before navigation.
4. Push/present webview controller with campaign URL.
5. Process callbacks in `userContentController:didReceiveScriptMessage:`.
6. Route navigation and external links in WKNavigation delegate callbacks.
7. Remove message handlers during teardown.
````

</details>
