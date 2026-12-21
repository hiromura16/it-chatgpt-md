# iOS JSブリッジパターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/ios/examples/js-bridge-patterns.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/ios/examples/js-bridge-patterns.md`

# iOS JSブリッジパターン

## 出口および共通のハンドルを注入して下さい

``````text
let exitHandlerScript = """
window.addEventListener('zoomCampaignSdk:ready', () => {
  if (window.zoomCampaignSdk) {
    window.zoomCampaignSdk.native = {
      exitHandler: { handle: function() { window.webkit.messageHandlers.zoomLiveSDKMessageHandler.postMessage('close_web_vc'); } },
      commonHandler: { handle: function(e) { window.webkit.messageHandlers.commonMessageHandler.postMessage(JSON.stringify(e)); } }
    };
  }
});
"""
``````

## 注入サポートHandoff

``````text
let handoffScript = """
window.addEventListener('support_handoff', (e) => {
  window.webkit.messageHandlers.support_handoff.postMessage(JSON.stringify(e.detail));
});
"""
``````

## URL処理方針

- `WKNavigationActionPolicyAllow` 信頼できるアプリ内ルートの対象
- `UIApplication.openURL` システムブラウザポリシー
- オプションのアプリ内ブラウザのルート(例1`SFSafariViewController`)。

---

<details>
<summary>原文を開く</summary>

````text
# iOS JS Bridge Patterns

## Inject Exit and Common Handlers

```swift
let exitHandlerScript = """
window.addEventListener('zoomCampaignSdk:ready', () => {
  if (window.zoomCampaignSdk) {
    window.zoomCampaignSdk.native = {
      exitHandler: { handle: function() { window.webkit.messageHandlers.zoomLiveSDKMessageHandler.postMessage('close_web_vc'); } },
      commonHandler: { handle: function(e) { window.webkit.messageHandlers.commonMessageHandler.postMessage(JSON.stringify(e)); } }
    };
  }
});
"""
```

## Inject Support Handoff

```swift
let handoffScript = """
window.addEventListener('support_handoff', (e) => {
  window.webkit.messageHandlers.support_handoff.postMessage(JSON.stringify(e.detail));
});
"""
```

## URL Handling Policy

- `WKNavigationActionPolicyAllow` for trusted in-app routes.
- `UIApplication.openURL` for system-browser policy.
- Optional in-app browser route (for example `SFSafariViewController`).
````

</details>
