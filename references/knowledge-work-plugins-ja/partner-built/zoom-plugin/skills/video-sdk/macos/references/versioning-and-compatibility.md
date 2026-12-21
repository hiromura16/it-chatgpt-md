# macOS のバージョン管理と互換性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/macos/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/macos/references/versioning-and-compatibility.md`

# macOS のバージョン管理と互換性

## パッケージの証拠

- SDKパッケージ: `zoom-video-sdk-macos-2.5.0.zip`
- 内部バージョンファイル: `v2.5.0 (75746)`
- 変更ログリンクは、パッケージコンテンツの外部です。

## 互換性のノート

- デスクトップフレームワークの統合とリリースごとに設定を安定的に署名するキープ。
- アップグレード後のフレームワークのリンクとアプリのエンタイトルを無効化します。
- リリースされた API を、参照ページから削除した API を、バージョンのジャンプ前に追跡します。

## 矛盾または漂流を観察する

- Changelog の詳細は外部にホストされます。パッケージは、ポインターリンクのみを提供します。
- 大規模なフレームワークバンドルには関連しないシンボルが含まれている場合があります。表面面積を最小限に抑えます。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Versioning and Compatibility

## Package evidence

- SDK package: `zoom-video-sdk-macos-2.5.0.zip`
- Internal version file: `v2.5.0 (75746)`
- Changelog link is external to package contents.

## Compatibility notes

- Keep desktop framework integration and signing settings stable per release.
- Revalidate framework linkage and app entitlements after upgrades.
- Track deprecated APIs from reference pages before jumping versions.

## Contradictions or drift to watch

- Changelog details are hosted externally; package only provides pointer links.
- Large framework bundles may include unrelated symbols; keep your surface area minimal.
````

</details>
