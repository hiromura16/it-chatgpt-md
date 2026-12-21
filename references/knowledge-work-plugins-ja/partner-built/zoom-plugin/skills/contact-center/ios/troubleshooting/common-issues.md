# iOSの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/ios/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/ios/troubleshooting/common-issues.md`

# iOSの一般的な問題

## サービスが始まりますが、決して見栄えません

原因:
- ミス `fetchUI` 処理または誤ったナビゲーションプレゼンテーションパス。

修正:
- 返されたビューコントローラーがメインスレッドに押し込まれていることを確認します。

## アプリの背景/会場内休憩セッション

原因:
- SDK に転送されていないアプリのライフサイクルコールバック。

修正:
- ワイヤーアプリは、ライフサイクルメソッドを`ZoomCCInterface`に委任します。

## 再結合URLが到着しましたが、フェールを再度囲んでください

原因:
- URLスキームの初期化やコンテキストが初期化されていない。

修正:
- 再コンパイル API を呼び出す前に URL の型設定、URL の設定を再結合し、コンテキストの設定を検証します。

## 重複またはスタトル・チャネル・セッション

原因:
- チャネルスイッチ中に、以前のサービスインスタンスがアクティブに残されます。

修正:
- チャネル/キャンペーンコンテキストを変更する際に、現在のエンゲージメントとサービス項目を再構築します。

## エラーコールバック署名のドリフト

原因:
- コールバックの非推奨の署名のみを実装しました。

修正:
- `onService:error:detail:description:` を実行し、必要に応じて互換性のラッパーを維持します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS Common Issues

## Service Starts But View Never Appears

Cause:
- Missing `fetchUI` handling or wrong navigation presentation path.

Fix:
- Ensure returned view controller is pushed/presented on main thread.

## App Background/Foreground Breaks Session

Cause:
- App lifecycle callbacks not forwarded to SDK.

Fix:
- Wire app delegate lifecycle methods to `ZoomCCInterface`.

## Rejoin URL Arrives But Rejoin Fails

Cause:
- URL scheme mismatch or context not initialized.

Fix:
- Verify URL types config, rejoin URL settings, and context setup before calling rejoin API.

## Duplicate or Stale Channel Sessions

Cause:
- Previous service instance left active during channel switches.

Fix:
- End current engagement and rebuild service item when changing channel/campaign context.

## Error Callback Signature Drift

Cause:
- Implemented only deprecated callback signature.

Fix:
- Implement `onService:error:detail:description:` and keep compatibility wrappers as needed.

````

</details>
