# アンドロイドの参照マップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/android/references/android-reference-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/android/references/android-reference-map.md`

# アンドロイドの参照マップ

## コアドキュメント

- スタート: https://developers.zoom.us/docs/virtual-agent/android/get-started/
- 統合シナリオ: https://developers.zoom.us/docs/virtual-agent/android/integration-scenarios/
- JavaScript イベント: https://developers.zoom.us/docs/virtual-agent/android/javascript-events/
- リソース: https://developers.zoom.us/docs/virtual-agent/android/resources/

## サンプルパターンの観察

- Java と Kotlin の実装は、同じブリッジ契約に従います。
- Bridge コマンド ルーティング センター周辺 `commonHandler` JSON ペイロード。
- `support_handoff` JSから発信され、ネイティブレイヤーで消費されるイベント

---

<details>
<summary>原文を開く</summary>

````text
# Android Reference Map

## Core Docs

- Get started: https://developers.zoom.us/docs/virtual-agent/android/get-started/
- Integration scenarios: https://developers.zoom.us/docs/virtual-agent/android/integration-scenarios/
- JavaScript events: https://developers.zoom.us/docs/virtual-agent/android/javascript-events/
- Resources: https://developers.zoom.us/docs/virtual-agent/android/resources/

## Observed Sample Patterns

- Java and Kotlin implementations follow the same bridge contract.
- Bridge command routing centers around `commonHandler` JSON payloads.
- `support_handoff` events are emitted from JS and consumed in native layer.
````

</details>
