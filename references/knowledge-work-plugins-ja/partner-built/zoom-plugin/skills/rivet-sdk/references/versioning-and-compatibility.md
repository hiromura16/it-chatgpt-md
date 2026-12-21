# リベットのVersioningおよび両立性

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/rivet-sdk/references/versioning-and-compatibility.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/rivet-sdk/references/versioning-and-compatibility.md`

# リベットのVersioningおよび両立性

## アップグレード戦略

標準アップグレードワークフローを使用する:
- [../../general/references/sdk-upgrade-workflow.md](../../general/references/sdk-upgrade-workflow.md)

リベットでは、アップグレードを3つの並列チェックとして扱います。
1. `@zoom/rivet` パッケージリリースの変更
2. ZoomAPI/eventペイロードの変更を根本的に
3. マーケットプレースアプリの設定とスコープの変更

## 互換性リスク

- モジュール/ユースの動作は、バージョンを横断する。
- エイリアスまたはエンドポイントラッパー署名の変更を入力します。
- イベントペイロードは、Webhookタイプの形状の違いを形づけます。
- ノードのランタイム/ランバダ環境で挙動が変化します。

## バージョン信号

- `@zoom/rivet` パッケージバージョンの `package.json`
- TypeDoc module/classes/type のエイリアス下 `zoom.github.io/rivet-javascript` .
- 変更ログの更新 https://developers.zoom.us/changelog/.

## 安全なアップグレードチェックリスト

- ピン電流とターゲット `@zoom/rivet`バージョン。
- 変更されたコンストラクタオプションとエンドポイントの TypeDoc モジュールページを比較します。
- ハンドラで使われるイベント名とペイロードフィールドを検証します。
- OAuth のインストール/コールバックフローとトークンの永続性を無効化します。
- パーモジュールポートと`/zoom/events`マッピングを無効化します。

---

<details>
<summary>原文を開く</summary>

````text
# Rivet Versioning and Compatibility

## Upgrade Strategy

Use the standard upgrade workflow:
- [../../general/references/sdk-upgrade-workflow.md](../../general/references/sdk-upgrade-workflow.md)

For Rivet, treat upgrades as three parallel checks:
1. `@zoom/rivet` package release changes
2. Underlying Zoom API/event payload changes
3. Marketplace app config and scope changes

## Compatibility Risks

- Module/auth behavior drift across versions.
- Type alias or endpoint wrapper signature changes.
- Event payload shape differences for webhook types.
- Receiver behavior changes in Node runtime/Lambda environments.

## Version Signals

- `@zoom/rivet` package version in `package.json`.
- TypeDoc module/classes/type aliases under `zoom.github.io/rivet-javascript`.
- Changelog updates under https://developers.zoom.us/changelog/.

## Safe Upgrade Checklist

- Pin current and target `@zoom/rivet` versions.
- Compare TypeDoc module pages for changed constructor options and endpoints.
- Validate event names and payload fields used by your handlers.
- Revalidate OAuth install/callback flow and token persistence.
- Revalidate per-module port and `/zoom/events` mapping.
````

</details>
