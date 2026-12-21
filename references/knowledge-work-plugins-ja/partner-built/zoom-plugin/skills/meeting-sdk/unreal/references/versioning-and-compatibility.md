# 非現実的なバージョン管理と互換性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/unreal/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/unreal/references/versioning-and-compatibility.md`

# 非現実的なバージョン管理と互換性

## 観察された版

- ローカルパッケージバージョン: `v6.1.5.43366` ( `UE v5.4.3` )
- ローカルパッケージ名: `zoom-meeting-sdk-unreal-engine-6.1.5-full`
- Docsベースライン:現在のUnreal Meeting SDK docsツリーがこのクロールでキャプチャされました。

## 互換性の練習

- SDK の統合前の Unreal エンジンバージョンの互換性を有効にします。
- C++ と Blueprint パスの両方で、ラッパー API の可用性を確認します。
- バージョン行列(非現実的なエンジンバージョンxラッパーバージョンxミーティングSDK動作)をキープします。

## 矛盾/漂流のノート

- Unrealパッケージ `CHANGELOG.md` は、Windows の changelog URL (packaging inconsistency) に現在ポイントされます。
- Wrapper は、変更されていないメソッドの Windows SDK からベース動作を参照します。 ラップパーリリースごとに仮定を検証します。
- Unreal wrapper パッケージ バージョンは、現在のモバイル/デスクトップパッケージストリームの後ろにあるこのワークスペーススナップショットです。

---

<details>
<summary>原文を開く</summary>

````text
# Unreal Versioning and Compatibility

## Observed Versions

- Local package version: `v6.1.5.43366` (`UE v5.4.3`)
- Local package naming: `zoom-meeting-sdk-unreal-engine-6.1.5-full`
- Docs baseline: current Unreal Meeting SDK docs tree captured on this crawl.

## Compatibility Practices

- Validate Unreal engine version compatibility before SDK integration.
- Confirm wrapper API availability in both C++ and Blueprint paths.
- Keep a version matrix (Unreal Engine version x wrapper version x Meeting SDK behavior).

## Contradiction/Drift Notes

- Unreal package `CHANGELOG.md` currently points to a Windows changelog URL (packaging inconsistency).
- Wrapper docs reference base behavior from Windows SDK for unchanged methods; verify assumptions per wrapper release.
- Unreal wrapper package version is behind current mobile/desktop package streams in this workspace snapshot.
````

</details>
