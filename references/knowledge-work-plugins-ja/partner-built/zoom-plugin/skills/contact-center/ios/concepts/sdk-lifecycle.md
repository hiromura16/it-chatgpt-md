# iOS SDK のライフサイクル

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/ios/concepts/sdk-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/ios/concepts/sdk-lifecycle.md`

# iOS SDK のライフサイクル

## コンテキスト初期化

1. 作成します。 `ZoomCCContext` .
2. ユーザー名、キャッシュフォルダ、オプションの共有設定を設定します。
3. コンテキストを`ZoomCCInterface.sharedInstance()`に設定します。

## サービス初期化パターン

1. ビルド `ZoomCCItem` .
2. チャンネルタイプを選択します。
- `.chat`
- `.video`
- `.ZVA`
- `.scheduledCallback`
3. チャンネルに応じて`entryId`または`apiKey`をポジレートします。
4. サービスインスタンスを取得します。
5. デリゲートの設定
6. コールセンター `initialize(with:)` .
7. コールセンター `login()` 必要な場所。
8. `fetchUI` および返されたビューのコントローラーを押して下さい。

## ライフサイクルブリッジング

これらのアプリはコールバックを委任します。
- `applicationDidBecomeActive` -> `appDidBecomeActive`
- `applicationWillResignActive` -> `appWillResignActive`
- `applicationDidEnterBackground` -> `appDidEnterBackgroud`
- `applicationWillTerminate` -> `appWillTerminate`

## 再結合の流れ

1. アプリの URL スキームと管理者が URL をリジョイントする設定を行います。
2. 転送する `open url` ハンドラを再度結合するためのコールバック.
3. 準備した`ZoomCCItem`でビデオサービスがAPIを再結合する呼び出し。
4. 完了ブロックで戻ったビューコントローラーを押します。

## クリーンアップ

- エンドサービス固有のエンゲージメントメソッド:
- `endChat`
- `endVideo`
- `endScheduledCallback`
- フロー設計で必要なとき、サービス`logout`/パターンを初期化します。

---

<details>
<summary>原文を開く</summary>

````text
# iOS SDK Lifecycle

## Context Initialization

1. Create `ZoomCCContext`.
2. Configure user name, cache folder, and optional share settings.
3. Set context on `ZoomCCInterface.sharedInstance()`.

## Service Initialization Pattern

1. Build `ZoomCCItem`.
2. Select channel type:
- `.chat`
- `.video`
- `.ZVA`
- `.scheduledCallback`
3. Populate `entryId` or `apiKey` depending on channel.
4. Get service instance.
5. Set delegate.
6. Call `initialize(with:)`.
7. Call `login()` where required.
8. `fetchUI` and push returned view controller.

## Lifecycle Bridging

Forward these app delegate callbacks:
- `applicationDidBecomeActive` -> `appDidBecomeActive`
- `applicationWillResignActive` -> `appWillResignActive`
- `applicationDidEnterBackground` -> `appDidEnterBackgroud`
- `applicationWillTerminate` -> `appWillTerminate`

## Rejoin Flow

1. Configure app URL scheme and admin rejoin URL.
2. Forward `open url` callback to rejoin handler.
3. Call video service rejoin API with prepared `ZoomCCItem`.
4. Push returned view controller in completion block.

## Cleanup

- End service-specific engagement methods:
- `endChat`
- `endVideo`
- `endScheduledCallback`
- Use service `logout` / uninitialize patterns when needed by flow design.

````

</details>
