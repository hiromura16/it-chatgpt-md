# アンドロイド WebView のライフサイクル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/android/concepts/webview-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/android/concepts/webview-lifecycle.md`

# アンドロイド WebView のライフサイクル

1. URL とポリシーのフラグで意図的に構築します。
2. WebView の設定 ( `JavaScriptEnabled` , 任意マルチウィンドウのサポート).
3. ページのインタラクションの前にユーザコンテキストの設定を注入します。
4. ブリッジスクリプトを `zoomCampaignSdk:ready` に注入します。
5. コールバックを経由して処理する `@JavascriptInterface` .
6. URL アクションとペイロードのルート化
7. 出口の参照を閉じてきれいにして下さい。

---

<details>
<summary>原文を開く</summary>

````text
# Android WebView Lifecycle

1. Build intent with URL and policy flags.
2. Configure WebView (`JavaScriptEnabled`, optional multi-window support).
3. Inject user context config before page interaction.
4. Inject bridge script on `zoomCampaignSdk:ready`.
5. Handle callbacks via `@JavascriptInterface`.
6. Route URL actions and handoff payloads.
7. Close view and clean references on exit.
````

</details>
