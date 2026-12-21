# プローブSDKのバージョンアップと互換性

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/references/versioning-and-compatibility.md`

# プローブSDKのバージョンアップと互換性

## アップグレード戦略

標準アップグレードワークフローを使用する:
- [../../general/references/sdk-upgrade-workflow.md](../../general/references/sdk-upgrade-workflow.md)

## 互換性リスク

- レンダリングオプションは、ドリフトを命名 ( `type` 対 `rendererType`) ドキュメント/例を渡る。
- レポートオブジェクトフィールド名付けドリフト ( `basicInfo` 対 `basicInfoEntries` , `supportedFeatures` 対 `featureEntries` ).
- ブラウザは、現在のブラウザバージョンとテーブルの年齢をサポートします。
- Runtime JS/WASM URL は、不正なマッチをオーバーライドします。

## 安全なアップグレードチェックリスト

- ピンとレコードの現在の/ターゲット`@zoom/probesdk`バージョン。
- 起動したドキュメント、API リファレンス、およびサンプルリポジトリの動作を比較します。
- ブラウザの行列ですべてのレンダラーターゲットを検証します。
- 診断完了と早期停止パスの両方を検証します。
- レポートスキーマアダプターとダウンストリームの消費者を検証します。
- 同じプローブSDKリリースにJS/WASMアセットをピンでし、混合バージョンの読み込みを防ぎます。
- JS/WASMの更新(指図やバージョンURL)のキャッシュ・ブッシュ戦略を追加します。
- プロダクションロールアウト前に、CDN/ブラウザのキャッシュ無効動作を確認します。

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Versioning and Compatibility

## Upgrade Strategy

Use the standard upgrade workflow:
- [../../general/references/sdk-upgrade-workflow.md](../../general/references/sdk-upgrade-workflow.md)

## Compatibility Risks

- Renderer option naming drift (`type` vs `rendererType`) across docs/examples.
- Report object field naming drift (`basicInfo` vs `basicInfoEntries`, `supportedFeatures` vs `featureEntries`).
- Browser support table age vs current browser versions.
- Runtime JS/WASM URL override mismatches.

## Safe Upgrade Checklist

- Pin and record current/target `@zoom/probesdk` version.
- Compare get-started docs, API reference, and sample repo behavior.
- Validate all renderer targets in your browser matrix.
- Validate both full diagnostic completion and early stop path.
- Validate report schema adapter and downstream consumers.
- Pin JS/WASM assets to the same Probe SDK release and prevent mixed-version loading.
- Add cache-busting strategy for JS/WASM updates (asset fingerprinting or versioned URLs).
- Confirm CDN/browser cache invalidation behavior before production rollout.
````

</details>
