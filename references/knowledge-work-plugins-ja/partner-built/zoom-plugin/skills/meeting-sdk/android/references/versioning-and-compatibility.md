# アンドロイドのVersioningおよび両立性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/references/versioning-and-compatibility.md`

# アンドロイドのVersioningおよび両立性

## 観察された版

- ローカルSDKパッケージ: `v6.7.5.37500`
- Docsベースライン: 現在のミーティングSDK Androidのドキュメントツリーがこのクロールでキャプチャされます。

## 互換性の練習

- Gradle の SDK の完全版。
- リリース間のenum/interfaceの追加を追跡します。
- 各 SDK の更新(より高いブレイクリスクとデフォルト UI)以降にカスタム UI フローを検証します。

## 矛盾/漂流のノート

- Docsには、レガシーと現在のパスのバリアント()が含まれている。 `add-features` 対決 `custom-ui/default-ui` セクション)。
- 一部のページタイトルには、機能的な API の違いではなく、doc-ジェネレーションの矛盾を示すサフィックスアーティファクト(例 `| MSDK | And` )が含まれます。

---

<details>
<summary>原文を開く</summary>

````text
# Android Versioning and Compatibility

## Observed Versions

- Local SDK package: `v6.7.5.37500`
- Docs baseline: current Meeting SDK Android docs tree captured on this crawl.

## Compatibility Practices

- Pin exact SDK artifact version in Gradle.
- Track enum/interface additions between releases.
- Validate custom UI flows after each SDK update (higher break risk vs default UI).

## Contradiction/Drift Notes

- Docs contain legacy and current path variants (`add-features` vs `custom-ui/default-ui` sections).
- Some page titles include suffix artifacts (for example `| MSDK | And`), indicating doc-generation inconsistencies, not functional API differences.
````

</details>
