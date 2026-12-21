# サンプル検証

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/references/samples-validation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/references/samples-validation.md`

# サンプル検証

検証済みのリポジトリ:
- https://github.com/zoom/virtual-assistant-android-sample
- https://github.com/zoom/virtual-assistant-iOS-sample

検証中に観察される最新のコミット:
- Android サンプル: `faab2b6` (2024-10-16), コミットメッセージ参照 `OpenUrl` 廃止.
- iOS サンプル: `dd31e95` (2024-10-16)、メッセージ参照URLの開口部方法の更新をコミットします。

## 確認された関連パターン

- `zoomCampaignSdk:ready` ネイティブブリッジ登録前のイベントのゲート
- `window.zoomCampaignSdk.native.exitHandler/commonHandler` 橋梁契約
- `support_handoff` JavaScriptからネイティブへ転送するイベント
- WebView URLポリシーは、アプリ内閲覧とシステムブラウザ間で分割します。

## 矛盾と洞窟

- 未推奨のマークを付けると、レガシーコマンド契約( `{"cmd":"openURL","value":"..."}`)を文書化したままのサンプルが残っています。
- ドキュメントでは「LiveSDK」と「仮想アシスタント」を併用し、サンプルクラスでネーミングする。
- 試料を実装パターンとして扱う、正式なネーミングソースではなく、サンプルを再利用します。

---

<details>
<summary>原文を開く</summary>

````text
# Samples Validation

Validated repositories:
- https://github.com/zoom/virtual-assistant-android-sample
- https://github.com/zoom/virtual-assistant-iOS-sample

Latest commit observed during validation:
- Android sample: `faab2b6` (2024-10-16), commit message references `OpenUrl` deprecation.
- iOS sample: `dd31e95` (2024-10-16), commit message references URL opening method update.

## Confirmed Relevant Patterns

- `zoomCampaignSdk:ready` event gating before native bridge registration.
- `window.zoomCampaignSdk.native.exitHandler/commonHandler` bridge contract.
- `support_handoff` event forwarding from JavaScript to native.
- WebView URL policy split between in-app browsing and system browser.

## Contradictions and Caveats

- Samples still document legacy command contract (`{"cmd":"openURL","value":"..."}`) while marking it deprecated.
- Naming in sample classes uses "LiveSDK" and "Virtual Assistant" while docs use "Virtual Agent".
- Treat sample repos as implementation patterns, not canonical naming source.
````

</details>
