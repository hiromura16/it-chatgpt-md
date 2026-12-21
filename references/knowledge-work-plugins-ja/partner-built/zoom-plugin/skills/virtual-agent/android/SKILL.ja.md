# 仮想エージェント（Android）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/android/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/android/SKILL.md`

## 定義情報

- 登録名　`virtual-agent/android`
- 用途　「WebViewによるZoom Virtual Agent Android 統合。Java/Kotlinブリッジコールバック、ネイティブURL処理、 support_handoff リレー、ライフサイクルセーフ埋め込みに使用します。」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「バーチャルエージェントアンドロイド」
  - "android webview zva" のウェブビュー
  - "zoomCampaignSdk:ready android" の動画を投稿しました。
  - " support_handoff アンドロイド"
  - 「Javascriptinterface」の使い方


# Zoomバーチャルエージェント - Android

公式の文書:
- https://developers.zoom.us/docs/virtual-agent/android/

## クイックリンク

1. [concepts/webview-lifecycle.md](concepts/webview-lifecycle.md)
2. [examples/js-bridge-patterns.md](examples/js-bridge-patterns.md)
3. [references/android-reference-map.md](references/android-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 統合モデル

- Android WebView でホストキャンペーン URL をホストします。
- 実行時間コンテキストを注入します。 ( `window.zoomCampaignSdkConfig` ).
- のためのJavaScript橋を登録します。 `exitHandler` , `commonHandler` , `support_handoff` .
- URLポリシーを`shouldOverrideUrlLoading`およびオプションのマルチウィンドウコールバックで適用します。

## 堅いガードレール

- JSコールバックを期待する前に、ハンドラを初期化します。
- 伝統を継承 `openURL` コマンドは互換性パスとしてのみ処理します。
- 優先 DOM リンクまたは `window.open` 処理と明示的なネイティブルーティング。

## チェーン

- 製品レベルのパターン: [../SKILL.md](../SKILL.ja.md)
- コンタクトセンターモバイルスコープ: [../../contact-center/android/SKILL.md](../../contact-center/android/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: virtual-agent/android
description: "Zoom Virtual Agent Android integration via WebView. Use for Java/Kotlin bridge callbacks, native URL handling, support_handoff relay, and lifecycle-safe embedding."
user-invocable: false
triggers:
  - "virtual agent android"
  - "android webview zva"
  - "zoomCampaignSdk:ready android"
  - "support_handoff android"
  - "javascriptinterface"
---

# Zoom Virtual Agent - Android

Official docs:
- https://developers.zoom.us/docs/virtual-agent/android/

## Quick Links

1. [concepts/webview-lifecycle.md](concepts/webview-lifecycle.md)
2. [examples/js-bridge-patterns.md](examples/js-bridge-patterns.md)
3. [references/android-reference-map.md](references/android-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Integration Model

- Host campaign URL in Android WebView.
- Inject runtime context (`window.zoomCampaignSdkConfig`).
- Register JavaScript bridge for `exitHandler`, `commonHandler`, `support_handoff`.
- Apply URL policy via `shouldOverrideUrlLoading` and optional multi-window callbacks.

## Hard Guardrails

- Initialize handlers before expecting JS callbacks.
- Treat legacy `openURL` command handling as compatibility path only.
- Prefer DOM links or `window.open` handling plus explicit native routing.

## Chaining

- Product-level patterns: [../SKILL.md](../SKILL.md)
- Contact Center mobile scope: [../../contact-center/android/SKILL.md](../../contact-center/android/SKILL.md)
````

</details>
