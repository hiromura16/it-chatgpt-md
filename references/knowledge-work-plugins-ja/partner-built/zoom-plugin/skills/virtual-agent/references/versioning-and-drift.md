# 検証とドリフト

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/references/versioning-and-drift.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/references/versioning-and-drift.md`

# 検証とドリフト

## ナンパリングドリフト

- 現在のドキュメントと製品名: **バーチャルエージェント** .
- 試料レポネーミングには、レガシー語の用語が残っています。 **virtual-assistant** , **liveSDK** , `ZMLiveSDKWebviewController` .
- 統合コードは、サンプルから従来のシンボル名をマッピングしながら、現在のドキュメントのセマティクスに従うべきです。

## 廃止またはレガシーパターン

- `openURL` コマンド JSON ペイロードは、2024 のサンプルコードコメントで非推奨にマークされます。
- 優先URLの起動パターン:
  - DOMアンカーリンク `target="_blank"` .
  - `window.open()` JavaScript のコンテキストで
  - WebView のネイティブ URL インターセプション

## 安定性戦略

- 準備ゲートの後ろにSDK呼び出しをラップします。
- ブリッジの定数を集中化し、コマンド/イベントの名前が分離されます。
- バックワードの互換性が要求されるところだけ、レガシーキーのフォールバックパスを保持します。

---

<details>
<summary>原文を開く</summary>

````text
# Versioning and Drift

## Naming Drift

- Current docs and product naming: **Virtual Agent**.
- Sample repo naming still includes legacy terms: **virtual-assistant**, **liveSDK**, `ZMLiveSDKWebviewController`.
- Integration code should follow current docs semantics while mapping legacy symbol names from samples.

## Deprecated or Legacy Patterns

- `openURL` command JSON payload is marked deprecated in 2024 sample code comments.
- Preferred URL launch patterns:
  - DOM anchor links with `target="_blank"`.
  - `window.open()` in JavaScript context.
  - Native URL interception in WebView delegates.

## Stability Strategy

- Wrap SDK calls behind readiness gates.
- Centralize bridge constants so command/event renames are isolated.
- Keep fallback path for legacy keys only where backward compatibility is required.
````

</details>
