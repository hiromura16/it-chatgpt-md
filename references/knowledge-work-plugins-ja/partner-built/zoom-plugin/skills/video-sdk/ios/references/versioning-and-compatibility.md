# iOS のバージョンアップと互換性

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/ios/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/ios/references/versioning-and-compatibility.md`

# iOS のバージョンアップと互換性

## パッケージの証拠

- SDKパッケージ: `zoom-video-sdk-iOS-2.5.0.zip`
- 内部バージョンファイル: `v2.5.0(33006)`
- 開発者支援ポータルで、外部に「Changelog」がホストされます。

## 互換性のノート

- iOS SDK を保ち、トークンの要求を同じリリース・トレインに整列させます。
- アップグレードの設定を埋め込むSwift/ObjCブリッジとフレームワークのチェックを解除します。
- マイナー/メジャーバージョンを移動する際に、iOS 参照から非推奨の API を監査します。

## 矛盾または漂流を観察する

- Changelog の内容はパッケージに束ねられません。リリースの詳細は外部です。
- コピーは、パッケージ間で異なります(iOSバンドルには2025が含まれています)。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Versioning and Compatibility

## Package evidence

- SDK package: `zoom-video-sdk-iOS-2.5.0.zip`
- Internal version file: `v2.5.0(33006)`
- Changelog is externally hosted via developer support portal.

## Compatibility notes

- Keep iOS SDK and backend token claims aligned to same release train.
- Recheck Swift/ObjC bridge and framework embedding settings on upgrade.
- Audit deprecated APIs from the iOS reference when moving minor/major versions.

## Contradictions or drift to watch

- Changelog content is not bundled in package; release details are external.
- Copyright footer differs across packages (iOS bundle includes 2025).
````

</details>
