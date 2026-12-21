# プローブSDK参照マップ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/references/probe-reference-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/references/probe-reference-map.md`

# プローブSDK参照マップ

## キヤノンドキュメント

- プロダクト ドキュメント: https://developers.zoom.us/docs/probe-sdk/
- スタート: https://developers.zoom.us/docs/probe-sdk/get-started/
- API リファレンス: https://marketplacefront.zoom.us/sdk/probe/index.html

## コアクラス

- `Prober`
- `Reporter`

## コアメソッド

グローバルな/クラス参照表面から:
- `requestMediaDevicePermission`
- `requestMediaDevices`
- `diagnoseAudio`
- `diagnoseVideo`
- `startToDiagnose`
- `stopToDiagnose`
- `stopToDiagnoseVideo`
- `releaseMediaStream`
- `reportBasicInfo`
- `reportFeatures`
- `cleanup`

## 主要エンタム/コンサルタント

- `RENDERER_TYPE`
- `NETWORK_QUALITY_LEVEL`
- `BANDWIDTH_QUALITY_LEVEL`
- `PROTOCOL_TYPE`
- `ERR_CODE`
- `SUPPORTED_FEATURE_INDEX`
- `BASIC_INFO_ATTR_INDEX`

## 変更履歴とパッケージ

- 変更履歴: https://developers.zoom.us/changelog/probe-sdk/
- npm package: https://www.npmjs.com/package/@zoom/probesdk
- サンプルソース: https://github.com/zoom/probesdk-web

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Reference Map

## Canonical Documentation

- Product docs: https://developers.zoom.us/docs/probe-sdk/
- Get started: https://developers.zoom.us/docs/probe-sdk/get-started/
- API reference: https://marketplacefront.zoom.us/sdk/probe/index.html

## Core Classes

- `Prober`
- `Reporter`

## Core Methods

From global/class reference surfaces:
- `requestMediaDevicePermission`
- `requestMediaDevices`
- `diagnoseAudio`
- `diagnoseVideo`
- `startToDiagnose`
- `stopToDiagnose`
- `stopToDiagnoseVideo`
- `releaseMediaStream`
- `reportBasicInfo`
- `reportFeatures`
- `cleanup`

## Key Enums/Constants

- `RENDERER_TYPE`
- `NETWORK_QUALITY_LEVEL`
- `BANDWIDTH_QUALITY_LEVEL`
- `PROTOCOL_TYPE`
- `ERR_CODE`
- `SUPPORTED_FEATURE_INDEX`
- `BASIC_INFO_ATTR_INDEX`

## Changelog and Package

- Changelog: https://developers.zoom.us/changelog/probe-sdk/
- npm package: https://www.npmjs.com/package/@zoom/probesdk
- sample source: https://github.com/zoom/probesdk-web
````

</details>
