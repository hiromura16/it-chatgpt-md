# iOS のバージョンアップと互換性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/ios/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/ios/references/versioning-and-compatibility.md`

# iOS のバージョンアップと互換性

## 観察された版

- ローカルSDKパッケージ: `v6.7.5.33005`
- Docsベースライン:このクロールでキャプチャされた現在のiOS会議SDKドキュメントツリー。

## 互換性の練習

- ピンの正確なSDKのパッケージ解放。
- アップグレードのカテゴリ/プロトコルメソッドの可用性を検証します。
- 再テストの背景/オーディオ割込みは、すべてのアップグレードが流れます。

## 矛盾/漂流のノート

- パッケージ `README.md` 一般的な会議SDKのドキュメントルートへのポイント, プラットフォームのdocsはライブ中 `/meeting-sdk/ios/` .
- パッケージ変更ログファイルは外部リンクのみでリンクします。 リリースごとに独自の統合のデルタメモを保持してください。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Versioning and Compatibility

## Observed Versions

- Local SDK package: `v6.7.5.33005`
- Docs baseline: current iOS Meeting SDK docs tree captured on this crawl.

## Compatibility Practices

- Pin exact SDK package release.
- Re-verify category/protocol method availability on upgrades.
- Re-test background/audio interruption flows every upgrade.

## Contradiction/Drift Notes

- Package `README.md` points to generic Meeting SDK docs root, while platform docs live at `/meeting-sdk/ios/`.
- Package changelog file only links externally; keep your own integration delta notes per release.
````

</details>
