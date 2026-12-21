# アンドロイドのVersioningおよび両立性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/android/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/android/references/versioning-and-compatibility.md`

# アンドロイドのVersioningおよび両立性

## パッケージの証拠

- SDKパッケージ: `zoom-video-sdk-android-2.5.0.zip`
- 内部版: `v2.5.0 (37500)`
- パッケージには、 `mobilertc.aar` およびサンプルモジュールが含まれています。

## 互換性のノート

- 同じビデオSDKリリースファミリーと一致したアプリやバックエンドトークンロジックをキープします。
- リリース全体でメソッドの追加/名前変更、リリースごとのピンSDKバージョンの読み込み
- アップグレード時に、プロガード/R8ルールと権限を無効化します。

## 矛盾または漂流を観察する

- 外部サポートポータルページへの変更ログポイント、パッケージの詳細なメモはありません。
- ドキュメントのサブページをクロールすると、動的ページが欠落する可能性があります。ビルド時に公式のドキュメントから確認します。

---

<details>
<summary>原文を開く</summary>

````text
# Android Versioning and Compatibility

## Package evidence

- SDK package: `zoom-video-sdk-android-2.5.0.zip`
- Internal version: `v2.5.0 (37500)`
- Package includes `mobilertc.aar` and sample modules.

## Compatibility notes

- Keep app and backend token logic aligned with the same Video SDK release family.
- Expect method additions/renames across releases; pin SDK version per release train.
- Revalidate proguard/R8 rules and permissions whenever upgrading.

## Contradictions or drift to watch

- Changelog points to external support portal pages, not in-package detailed notes.
- Crawl of docs subpages may miss dynamic pages; confirm against official docs at build time.
````

</details>
