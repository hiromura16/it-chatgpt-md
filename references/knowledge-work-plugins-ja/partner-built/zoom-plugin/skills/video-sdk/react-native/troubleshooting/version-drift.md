# バージョンドリフト

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/troubleshooting/version-drift.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/troubleshooting/version-drift.md`

# バージョンドリフト

ネイティブラッパー、ネイティブビデオSDK、およびドキュメントは独立して漂流する可能性があります。

## アップグレードチェックリスト

1. ラップパーパッケージのバージョンとエクスポートされたタイプのシグネチャを比較します。
2. 設定/プロパティ名と列数の定数を再度チェックします。
3. 再テストフルライフサイクル: init -> Join -> メディア/ヘルパー呼び出し -> 残します → クリーンアップ.
4. アプリリスナーで使われるイベントタイプを再検証します。
5. iOSとAndroidの両方で煙テストを再実行します。

---

<details>
<summary>原文を開く</summary>

````text
# Version Drift

React Native wrapper, native Video SDKs, and docs may drift independently.

## Upgrade checklist

1. Compare wrapper package version and exported type signatures.
2. Re-check join config/property names and enum constants.
3. Re-test full lifecycle: init -> join -> media/helper calls -> leave -> cleanup.
4. Re-validate event types used in app listeners.
5. Re-run smoke tests on both iOS and Android.
````

</details>
