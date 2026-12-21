# ユニティ・バージョンアップと互換性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/references/versioning-and-compatibility.md`

# ユニティ・バージョンアップと互換性

## パッケージの証拠

- Wrapper パッケージ: `unity-zoom-video-sdk-0.0.2-beta.zip`
- コンテンツ `ZoomVideoSDK.unitypackage` ラッパーバンドル。

## 互換性のノート

- Unity のラッパー・バージョンはネイティブとは独立しています。 Android/iOS/macOS SDK ストリーム。
- 実装前に、ラッパー参照のドキュメントで使用される各 API/event を検証します。
- ラップパーを、潜在的に部分的な機能面とネイティブSDKとして扱う。

## 矛盾または漂流を観察する

- Wrapper リリース ( `0.0.2-beta` ) ネイティブ 2.5.0 パッケージファミリーの背後にある。
- 一部のドキュメントとフィーチャー名は、ラッパーとネイティブプラットフォームの参照と異なる場合があります。

---

<details>
<summary>原文を開く</summary>

````text
# Unity Versioning and Compatibility

## Package evidence

- Wrapper package: `unity-zoom-video-sdk-0.0.2-beta.zip`
- Contains `ZoomVideoSDK.unitypackage` wrapper bundle.

## Compatibility notes

- Unity wrapper versioning is independent from native Android/iOS/macOS SDK streams.
- Validate each API/event used in wrapper reference docs before implementation.
- Treat wrapper as potentially partial feature surface versus native SDKs.

## Contradictions or drift to watch

- Wrapper release (`0.0.2-beta`) is substantially behind native 2.5.0 package family.
- Some docs and feature names may differ between wrapper and native platform references.
````

</details>
