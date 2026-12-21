# SDK macOSガイド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/macos/macos.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/macos/macos.md`

# SDK macOSガイド

## 範囲

macOS Meeting SDK は、デフォルト/カスタム UI、auth、join/start、およびミーティング機能コントローラーの統合です。

## 検証スナップショット

- Docs のカバレッジには、 get-started,integr, start/join/auth パス、デフォルト UI、カスタム UI、サービス品質、エラーコードページが含まれます。
- APIリファレンススナップショットには、クラス/プロトコルマップ、グローバル/ファンクションページ、ファイルレベルの参照が含まれます。
- ローカルパッケージのチェック: `zoom-sdk-macos-6.7.6.75900` with `ZoomSDKSample` およびネイティブmacOSアプリソース。

## 実践的な指導

1. デフォルト UI フローを最初に取得します。
2. カスタムUIを追加し、高度な制御を増分します。
3. 検証 immersive/share/annotation 各SDKのアップグレード後に機能パス。

---

<details>
<summary>原文を開く</summary>

````text
# Meeting SDK macOS Guide

## Scope

macOS Meeting SDK integration for default/custom UI, auth, join/start, and in-meeting feature controllers.

## Validation Snapshot

- Docs coverage includes: get-started, integrate, start/join/auth paths, default UI, custom UI, service quality, and error-code pages.
- API reference snapshot includes class/protocol maps, globals/functions pages, and file-level references.
- Local package checked: `zoom-sdk-macos-6.7.6.75900` with `ZoomSDKSample` and native macOS app sources.

## Practical Guidance

1. Get stable default UI flow first.
2. Add custom UI and advanced controls incrementally.
3. Validate immersive/share/annotation feature paths after each SDK upgrade.
````

</details>
