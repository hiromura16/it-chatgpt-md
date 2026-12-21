# バージョンドリフト

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/troubleshooting/version-drift.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/troubleshooting/version-drift.md`

# バージョンドリフト

フラッタラッパー、ネイティブSDK、およびドキュメントは独立して漂流できます。

## アップグレードチェックリスト

1. 実際のパッケージコンテンツで、ラッパーバージョンのメタデータと変更履歴を比較します。
2. API の enum 名とヘルパーメソッドのシグネチャを返し、無効化します。
3. 再テストのライフサイクル: init -> Join -> media -> left -> cleanup.
4. イベントの定数とエラー処理マッピングを再チェックします。
5. 煙テストを再実行する chat/share/recording/transcription ご使用の場合

---

<details>
<summary>原文を開く</summary>

````text
# Version Drift

Flutter wrapper, native SDKs, and docs can drift independently.

## Upgrade checklist

1. Compare wrapper version metadata and changelog with actual package content.
2. Re-validate API enum names and helper method signatures.
3. Re-test lifecycle: init -> join -> media -> leave -> cleanup.
4. Re-check event constants and error handling mappings.
5. Re-run smoke tests for chat/share/recording/transcription if used.
````

</details>
