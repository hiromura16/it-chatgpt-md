# Web共通課題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/web/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/web/troubleshooting/common-issues.md`

# Web共通課題

## `zoomCampaignSdk` 未定義

原因:
- 準備イベントの前に電話が起こります。

修正:
- SDKメソッドを呼び出す前に`zoomCampaignSdk:ready`待ちます。

## ウィジェットはロードしません

原因:
- CSP またはドメインの許可リストブロックスクリプト/ネットワークアクセス。

修正:
- CSPヘッダーとマーケットプレースドメインを更新すると、リストエントリが許可されます。

## PWAで欠損するApp Context Header

原因:
- PWAパスは提供しません `x-zoom-app-context` ヘッダーは一貫して。

修正:
- 利用条件 `getAppContext()` トークンの復号化フローをバックエンドします。

## エンゲージメントデータがオーバーライドされる

原因:
- 代わりに、グローバルにキーを割り当てられた `engagementId`。

修正:
- エンゲージメントキーごとに状態を持続し、復元します。

## スマートエンベッドイベント 受け取らない

原因:
- postMessageのリスナーの起源/タイプろ過不足しているか、または不正確です。

修正:
- 厳しいメッセージ処理を実施し、必要な init/search イベントに応答します。

---

<details>
<summary>原文を開く</summary>

````text
# Web Common Issues

## `zoomCampaignSdk` Is Undefined

Cause:
- Calls happen before readiness event.

Fix:
- Wait for `zoomCampaignSdk:ready` before calling SDK methods.

## Widget Does Not Load

Cause:
- CSP or domain allow-list blocks script/network access.

Fix:
- Update CSP headers and Marketplace domain allow list entries.

## App Context Header Missing in PWA

Cause:
- PWA path does not provide `x-zoom-app-context` header consistently.

Fix:
- Use `getAppContext()` and backend token decryption flow.

## Engagement Data Gets Overwritten

Cause:
- State keyed globally instead of by `engagementId`.

Fix:
- Persist and restore state per engagement key.

## Smart Embed Events Not Received

Cause:
- postMessage listener origin/type filtering missing or incorrect.

Fix:
- Implement strict message handling and respond to required init/search events.

````

</details>
