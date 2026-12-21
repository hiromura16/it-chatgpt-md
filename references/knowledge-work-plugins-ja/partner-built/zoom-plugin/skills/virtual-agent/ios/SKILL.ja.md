# 仮想エージェント（iOS）

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/ios/SKILL.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/ios/SKILL.md`

## 定義情報

- 登録名　`virtual-agent/ios`
- 用途　「WKWebView による Zoom 仮想エージェント iOS 統合。Swift/Objective-C スクリプトのインジェクション、メッセージハンドラ、 support_handoff リレー、URL ルーティングポリシーの使用」
- 利用者による呼び出し　`false`
呼び出しの例
  - 「バーチャルエージェント ios」
  - "wkwebview zva" の使い方
  - " support_handoff ios"
  - "zoomCampaignSdk:ready ios" の動画を
  - "wkusercontentcontroller" は、


# Zoomバーチャルエージェント - iOS

公式の文書:
- https://developers.zoom.us/docs/virtual-agent/ios/

## クイックリンク

1. [concepts/webview-lifecycle.md](concepts/webview-lifecycle.md)
2. [examples/js-bridge-patterns.md](examples/js-bridge-patterns.md)
3. [references/ios-reference-map.md](references/ios-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## 統合モデル

- キャンペーンURLを`WKWebView`にロードします。
- 注入 `window.zoomCampaignSdkConfig` 使用 `WKUserScript`
- exit/common/handoff フローのメッセージハンドラを登録します。
- ナビゲーションデリゲート( `in-app` , `SFSafariViewController` , システムブラウザ)のURL動作を処理します。

## 堅いガードレール

- ウェブインタラクションの前にスクリプトとハンドラを登録します。
- iOS 14.5 + 必要な動作をダウンロードします。
- 推奨される `openURL` コマンドはフォールバックのみでサポートします。

## チェーン

- 製品レベルのパターン: [../SKILL.md](../SKILL.ja.md)
- コンタクトセンターモバイルスコープ: [../../contact-center/ios/SKILL.md](../../contact-center/ios/SKILL.ja.md)

---

<details>
<summary>原文を開く</summary>

````text
---
name: virtual-agent/ios
description: "Zoom Virtual Agent iOS integration via WKWebView. Use for Swift/Objective-C script injection, message handlers, support_handoff relay, and URL routing policies."
user-invocable: false
triggers:
  - "virtual agent ios"
  - "wkwebview zva"
  - "support_handoff ios"
  - "zoomCampaignSdk:ready ios"
  - "wkusercontentcontroller"
---

# Zoom Virtual Agent - iOS

Official docs:
- https://developers.zoom.us/docs/virtual-agent/ios/

## Quick Links

1. [concepts/webview-lifecycle.md](concepts/webview-lifecycle.md)
2. [examples/js-bridge-patterns.md](examples/js-bridge-patterns.md)
3. [references/ios-reference-map.md](references/ios-reference-map.md)
4. [troubleshooting/common-issues.md](troubleshooting/common-issues.md)

## Integration Model

- Load campaign URL in `WKWebView`.
- Inject `window.zoomCampaignSdkConfig` using `WKUserScript`.
- Register message handlers for exit/common/handoff flows.
- Handle URL behavior in navigation delegates (`in-app`, `SFSafariViewController`, or system browser).

## Hard Guardrails

- Register scripts and handlers before web interaction.
- Handle iOS 14.5+ download behavior where needed.
- Keep deprecated `openURL` command support as fallback only.

## Chaining

- Product-level patterns: [../SKILL.md](../SKILL.md)
- Contact Center mobile scope: [../../contact-center/ios/SKILL.md](../../contact-center/ios/SKILL.md)
````

</details>
