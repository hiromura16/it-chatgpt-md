# macOS のバージョン管理と互換性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/macos/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/macos/references/versioning-and-compatibility.md`

# macOS のバージョン管理と互換性

## 観察された版

- ローカルSDKパッケージ: `v6.7.6.75900`
- Docsベースライン:現在のmacOS Meeting SDK ドキュメントツリーがこのクロールでキャプチャされます。

## 互換性の練習

- アップグレード時にSDKパッケージを正確にピン化し、コントローラ/デレゲート契約を再テストします。
- アップグレードテスト中にカスタムUI機能( annotation/share/immersive)を最初に確認します。
- ホスト専用フローとウェビナー固有のフローのリリースチェックリストを維持します。

## 矛盾/漂流のノート

- Docsには、トップレベルとネストされた高度なフィードパスの両方が含まれている。これらを並列ドキュメント組織として扱い、APIを分離しない。
- パッケージの Changelog は外部リンクベースで、ローカルアップグレードノートを正確に動作変更できるように維持します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Versioning and Compatibility

## Observed Versions

- Local SDK package: `v6.7.6.75900`
- Docs baseline: current macOS Meeting SDK docs tree captured on this crawl.

## Compatibility Practices

- Pin exact SDK package and re-test controller/delegate contracts on upgrade.
- Verify custom UI features (annotation/share/immersive) first during upgrade testing.
- Maintain a release checklist for host-only and webinar-specific flows.

## Contradiction/Drift Notes

- Docs contain both top-level and nested advanced-feature paths; treat them as parallel documentation organization, not separate APIs.
- Changelog in package is external-link based; maintain local upgrade notes for exact behavior changes.
````

</details>
