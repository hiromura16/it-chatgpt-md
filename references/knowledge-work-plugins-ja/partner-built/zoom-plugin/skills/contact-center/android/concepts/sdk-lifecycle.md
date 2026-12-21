# アンドロイドSDKのライフサイクル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/android/concepts/sdk-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/android/concepts/sdk-lifecycle.md`

# アンドロイドSDKのライフサイクル

## スタートアップ

1. 一度に初期化 `Application.onCreate` .
2. チャンネル起動前に、任意に設定/更新コンテキストユーザ名。

## チャネルの初期化

1. からサービスを入手する `ZoomCCInterface` .
2. ビルド `ZoomCCItem` と:
- `sdkType`
- `entryId` または `apiKey`
- `serverType`
- 必要なときにキャンペーンフィールド
3. `service.init(item)`.
4. リスナーを追加します。

## リリース

1. チャット/ZVA:
- コール `login()` それから `fetchUI()`
2. ビデオ:
- 必要に応じてプレビュー/自動ジョイントオプションを設定します。
- call `fetchUI()` ; ログインは通常、ビデオフローの内にあります。
3. スケジュールされたコールバック:
- と init `apiKey` .
- `fetchUI()`.

## エンドおよびクリーンアップ

1. エンドエンゲージメント (End婚約) `endChat` / `endVideo` ) 必要とされる場合。
2. `logoff()` コールバックを止める必要がある場合
3. `releaseZoomCCService(key)` 涙の経路 ( `onDestroy` ).

## キャンペーンモード

1. キャンペーン API キーでキャンペーンをリクエストします。
2. キャンペーンメタデータからチャネルを選択します。
3. キャンペーンモード項目を使用してサービスを再初期化します。
4. スイッチの前にチャネルサービスをリリースまたは終了します。

---

<details>
<summary>原文を開く</summary>

````text
# Android SDK Lifecycle

## Startup

1. Initialize once in `Application.onCreate`.
2. Optionally set/update context user name before channel launch.

## Channel Initialization

1. Get service from `ZoomCCInterface`.
2. Build `ZoomCCItem` with:
- `sdkType`
- `entryId` or `apiKey`
- `serverType`
- campaign fields when needed
3. `service.init(item)`.
4. Add listener(s).

## Launch

1. Chat/ZVA:
- call `login()` then `fetchUI()`.
2. Video:
- configure preview/auto-join options as needed.
- call `fetchUI()`; login is typically internal for video flow.
3. Scheduled callback:
- init with `apiKey`.
- `fetchUI()`.

## End and Cleanup

1. End engagement (`endChat` / `endVideo`) when needed.
2. `logoff()` when you need to stop callbacks.
3. `releaseZoomCCService(key)` in teardown paths (`onDestroy`).

## Campaign Mode

1. Request campaigns with campaign API key.
2. Select channel from campaign metadata.
3. Reinitialize service using campaign-mode item.
4. Release or end conflicting channel services before switch.

````

</details>
