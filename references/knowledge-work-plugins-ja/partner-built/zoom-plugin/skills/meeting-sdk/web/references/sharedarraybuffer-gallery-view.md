# 共有配列バッファとギャラリービュー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/web/references/sharedarraybuffer-gallery-view.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/web/references/sharedarraybuffer-gallery-view.md`

## 定義情報

タイトル:「Web:共有アレイバッファとギャラリービュー」


# 共有配列バッファとギャラリービュー

多数のミーティングSDK Webの問題は、ギャラリービューやパフォーマンスを言及するクロスオリジン分離が欠如して引き起こされます。

## 質問するべきこと

- それらは**クライアントビュー**(CDN)または**コンポーネントビュー**(npm)を使用していますか?
- アプリが上手く機能している **HTTPS** ?
- ブラウザのレポートは `crossOriginIsolated === true` ?

## 症状

- 「SharedArrayBuffer は定義されていません」
- 「あなたのブラウザはギャラリービューをサポートしていません」
- 特定の機械/ブラウザの性能の低下

## 何をすべきか

1. 必要な COOP/COEP ヘッダでアプリをサーブするので、 `crossOriginIsolated` は真になります。
2. 分離を解除するコンテキストでアプリを埋め込むことを避けてください(一部iframes/proxies)。
3. 環境が分離できない(エンタープライズプロキシ、非互換埋め込む)場合、ギャラリービュー/HD機能をベスト・フィールとして扱い、優雅にフォールバックします。

## デバッグチェックリスト

- DevToolsコンソール:
  - `window.crossOriginIsolated`は、SAB固有の機能の `true` である必要があります。
- 必須ヘッダーを検証します。 **全て すべて** 関連する応答(HTML + JS + WASM)。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Web: SharedArrayBuffer and Gallery View"
---

# Web: SharedArrayBuffer and Gallery View

Many Meeting SDK Web issues that mention gallery view or performance are caused by missing cross-origin isolation.

## What to Ask

- Are they using **Client View** (CDN) or **Component View** (npm)?
- Is the app served over **HTTPS**?
- Does the browser report `crossOriginIsolated === true`?

## Symptoms

- “SharedArrayBuffer is not defined”
- “Your browser doesn’t support gallery view”
- performance degradation on certain machines/browsers

## What to Do

1. Serve the app with the required COOP/COEP headers so `crossOriginIsolated` can become true.
2. Avoid embedding the app in contexts that break isolation (some iframes/proxies).
3. If the environment cannot be isolated (enterprise proxy, incompatible embeds), treat gallery view / HD features as best-effort and fall back gracefully.

## Debug Checklist

- In DevTools console:
  - `window.crossOriginIsolated` should be `true` for SAB-dependent features.
- Verify required headers are present on **all** relevant responses (HTML + JS + WASM).

````

</details>
