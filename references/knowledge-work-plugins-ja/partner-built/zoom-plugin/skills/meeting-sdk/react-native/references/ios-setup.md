# iOS セットアップノート

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/ios-setup.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/ios-setup.md`

# iOS セットアップノート

パッケージのサンプル プロジェクトで観察:

- Podfileには、React Nativeの統合と必要な権限Podが含まれています。
- Wrapper は、オプションの init フィールドをサポートしています。
  - `bundleResPath`
  - `appGroupId`
  - `replaykitBundleIdentifier`

これらは、カスタムリソースパスとスクリーン共有スタイルのセットアップに関連しています。

iOS のデプロイ対象と、RN バージョンに対する Podfile の設定を確認します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Setup Notes

Observed in package sample project:

- Podfile includes React Native integration and required permissions pods.
- Wrapper supports optional init fields:
  - `bundleResPath`
  - `appGroupId`
  - `replaykitBundleIdentifier`

These are relevant for custom resource path and screen-share style setups.

Confirm iOS deployment target and Podfile settings against your RN version.
````

</details>
