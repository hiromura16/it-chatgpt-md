# 一般的なドリフトとブレイク

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/troubleshooting/common-drift-and-breaks.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/troubleshooting/common-drift-and-breaks.md`

# 一般的なドリフトとブレイク

## SDK は準備ができません

症状:
- `window.zoomCampaignSdk` は未定義です。

修正:
- ロジックを後で登録する `zoomCampaignSdk:ready` .
- ご希望の方 `waitForReady()` ご利用可能

## キャンペーン構成がまだ未表示

チェック:
- Android/iOS WebView を使用した場合、キャンペーンターゲティングがモバイルを含むことを確認します。
- スタイル/コンフィグ API ネットワークのレスポンスを検証します。

## サブドメイン/ログイン失敗

症状:
- サブドメイン接続の問題によりログインが失敗します。

修正:
- Virtual Agent の環境設定でサブドメインの allowlist と環境設定を確認します。

## スクリプトタグは、本質的にインフォニストをロードします

原因:
- `defer` 特定のサードパーティリンクフローで実行順序を破ることができます。

修正:
- このページのライフサイクルに基づいて`defer`または`async`を削除してください。

## 廃止されたURLコマンドの使用

症状:
- レガシー `openURL` コマンドパスは、バージョン間で予測不可能な動作をします。

修正:
- DOMリンク( `target="_blank"`)または`window.open`と、ネイティブナビゲーションハンドラを明示的に使用してください。

---

<details>
<summary>原文を開く</summary>

````text
# Common Drift and Breaks

## SDK Not Ready

Symptoms:
- `window.zoomCampaignSdk` is undefined.

Fix:
- Register logic only after `zoomCampaignSdk:ready`.
- Prefer `waitForReady()` when available.

## Campaign Configured but Not Showing

Checks:
- Confirm campaign targeting includes mobile when using Android/iOS WebView.
- Validate style/config API network responses.

## Subdomain/Login Failures

Symptoms:
- Login fails due to subdomain connection issue.

Fix:
- Verify subdomain allowlist and environment settings in Virtual Agent preferences.

## Script Tag Loads Inconsistently

Cause:
- `defer` can break execution order in certain third-party-link flows.

Fix:
- Remove `defer` or use `async` based on page lifecycle.

## Deprecated URL Command Usage

Symptoms:
- Legacy `openURL` command path behaves unpredictably across versions.

Fix:
- Use DOM links (`target="_blank"`) or `window.open` and explicit native navigation handlers.
````

</details>
