# サンプル検証要約

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/references/samples-validation.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/references/samples-validation.md`

# サンプル検証要約

この要約では、ライフサイクルとアーキテクチャがこれらの参照に対してチェックします。

- コンテンツ:
- https://github.com/zoom/ZCC-Zoom-App-Advanced-Sample
- https://github.com/zoom/zcc-javascript-quickstart
- https://github.com/zoom/zcc-nextjs-sample
- iOSパッケージ: `ios-zccsdk-5.2.0.zip`
- アンドロイドパッケージ: `android-zccsdk-5.2.0.zip`

## 確認されたライフサイクルパターン

1. コンタクトセンターアプリ(Zoom Apps SDK):
- 機能の設定
- エンゲージメントコンテキスト/ステータスをクエリします。
- エンゲージメント変更イベントの購読
- パーシスト状態 `engagementId` .

2. アンドロイドネイティブ:
- 初期化 `Application.onCreate`
- サービス `init` と `ZoomCCItem`
- チャンネルを提示するために`fetchUI`を使用します。
- `logoff` 清掃と `releaseZoomCCService`

3. iOS ネイティブ:
- セット `ZoomCCInterface.sharedInstance().context`
- アイテムでサービス初期化
- 用途 `fetchUI` を表示
- 転送アプリのライフサイクルコールバックをSDKへ。
- ハンドラパスを再度接続して、ビデオ再接続を行います。

## 矛盾および漂流信号

- 一部のドキュメントでは、項目ベースの初期化を強調しながら、現在の参照が簡素化された `service.init("EntryId")` 署名が表示されます。
- iOS は、以前のサンプル/ドキュメントにエラーコールバックがまだ表示されます。
- 一部のパブリックサンプルマニフェストには、期待するコンタクトセンターの組み込み設定と競合する値が含まれており、環境ごとに見直しする必要があります。
- クラッディングの参照ページには、パーサーアーティファクト(parser artifacts)が含まれています。 `TODO` /error pages) and should not be treated as canonical API surfaces.

## 運営ガイド

- アーキテクチャの指導としてサンプルを扱います, 真実の不変なソースではありません.
- この順序で競合を解決する:
1. 現行の公式ドキュメント。
2. 現在のプラットフォーム API リファレンス。
3. 最新のSDKヘッダー/バイナリー。
4. サンプル。

---

<details>
<summary>原文を開く</summary>

````text
# Samples Validation Summary

This summary captures lifecycle and architecture checks against these references:

- Web:
- https://github.com/zoom/ZCC-Zoom-App-Advanced-Sample
- https://github.com/zoom/zcc-javascript-quickstart
- https://github.com/zoom/zcc-nextjs-sample
- iOS package: `ios-zccsdk-5.2.0.zip`
- Android package: `android-zccsdk-5.2.0.zip`

## Confirmed Lifecycle Patterns

1. Contact Center App (Zoom Apps SDK):
- Configure capabilities.
- Query engagement context/status.
- Subscribe to engagement change events.
- Persist state by `engagementId`.

2. Android Native:
- Initialize in `Application.onCreate`.
- Service `init` with `ZoomCCItem`.
- Use `fetchUI` to present channel.
- `logoff` and `releaseZoomCCService` on cleanup.

3. iOS Native:
- Set `ZoomCCInterface.sharedInstance().context`.
- Initialize service with item.
- Use `fetchUI` to present.
- Forward app lifecycle callbacks to SDK.
- Use rejoin handler path for video reconnect.

## Contradictions and Drift Signals

- Some docs show simplified `service.init("EntryId")` signatures while current references emphasize item-based initialization.
- iOS deprecated error callback still appears in older sample/docs.
- Some public sample manifests contain values that conflict with expected Contact Center embedding configuration and should be reviewed per environment.
- Scraped reference pages include parser artifacts (`TODO`/error pages) and should not be treated as canonical API surfaces.

## Operational Guidance

- Treat samples as architecture guidance, not immutable source of truth.
- Resolve conflicts in this order:
1. Current official docs.
2. Current platform API reference.
3. Latest shipped SDK headers/binaries.
4. Samples.

````

</details>
