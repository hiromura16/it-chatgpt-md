# プローブSDK共通課題

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/troubleshooting/common-issues.md`

# プローブSDK共通課題

## 権限は拒否または欠落したストリーム

症状:
- パーミッションはリクエストエラーを返します。
- 診断のために返されるストリーム無し。

チェック:
- HTTPS/secure コンテキストが使用されます。
- 安全なコンテキスト( `http://`、混合コンテンツ、ブロックされたiframeパーミッションポリシー)は無関係ではありません。
- ブラウザレベルのカメラ/マイク権限が付与されます。
- デバイスは別のアプリでロックされていない。

## 検出される媒体装置無し

症状:
- `requestMediaDevices` 空のセットを返します。 mic/camera/speaker.

チェック:
- OSレベルのプライバシー設定により、ブラウザデバイスへのアクセスが許可されます。
- 外部USB/Bluetoothデバイスは、ページ負荷前に接続されます。
- 仮想デバイスドライバは、ブラウザによってインストールされ、認識されます。
- ブラウザの企業ポリシーは、メディアデバイス列挙をブロックしていません。

## ビデオ診断はレンダリングに失敗します

症状:
- `diagnoseVideo` エラーまたは空白のターゲット。

チェック:
- レンダーオプションキーとターゲットマッチ選択したレンダラー。
- `video-tag` レンダーは HTMLVideoElement ターゲットを使用します。
- WebGL/WebGL2/WebGPU レンダーは、キャンバス/オフスクリーンのキャンバスターゲットを使用します。

## ネットワーク診断は決して完了しません

症状:
- `startToDiagnose` 最終報告書は、予想期間内に返しません。

チェック:
- `probeDuration` と `connectTimeout` の値は、妥当です。
- ドメインとオプションのJS/WASM URL が到達可能。
- ブラウザ/ネットワークポリシーは、プロービングパスをブロックしません。

## アプリコードのフィールドの不一致を報告する

症状:
- 最終報告書を解析する際に未定義のフィールド。

チェック:
- 互換性アダプタを追加 `basicInfo` 対決 `basicInfoEntries` .
- 互換性アダプタを追加 `supportedFeatures` 対決 `featureEntries` .
- ピン SDK バージョンとパーサテストをそのバージョンに整列します。

## 診断後の残留リソース使用

症状:
- カメラインジケータは、アクティブのまま.
- 画面を離れると、メモリ/ネットワークの使い方がパーシスストされます。

チェック:
- コールセンター `stopToDiagnoseVideo` and/or `releaseMediaStream` .
- コールセンター `stopToDiagnose` 早口に。
- コールセンター `cleanup()` ルート/ページ涙。

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Common Issues

## Permissions denied or missing streams

Symptoms:
- Permission request returns error.
- No stream returned for diagnostics.

Checks:
- HTTPS/secure context is used.
- Not in insecure context (`http://`, mixed content, blocked iframe permissions policy).
- Browser-level camera/mic permissions are granted.
- Device is not locked by another app.

## No media devices detected

Symptoms:
- `requestMediaDevices` returns empty sets for mic/camera/speaker.

Checks:
- OS-level privacy settings allow browser device access.
- External USB/Bluetooth devices are connected before page load.
- Virtual device drivers are installed and recognized by the browser.
- Browser enterprise policies are not blocking media device enumeration.

## Video diagnostic fails to render

Symptoms:
- `diagnoseVideo` error or blank target.

Checks:
- Renderer option key and target match selected renderer.
- `video-tag` renderer uses HTMLVideoElement target.
- WebGL/WebGL2/WebGPU renderers use canvas/offscreen canvas target.

## Network diagnostic never completes

Symptoms:
- `startToDiagnose` does not return final report in expected duration.

Checks:
- `probeDuration` and `connectTimeout` values are reasonable.
- Domain and optional JS/WASM URLs are reachable.
- Browser/network policies do not block probing paths.

## Report field mismatch in app code

Symptoms:
- Undefined fields when parsing final report.

Checks:
- Add compatibility adapter for `basicInfo` vs `basicInfoEntries`.
- Add compatibility adapter for `supportedFeatures` vs `featureEntries`.
- Pin SDK version and align parser tests to that version.

## Residual resource usage after diagnostics

Symptoms:
- Camera indicator remains active.
- Memory/network usage persists after leaving page.

Checks:
- Call `stopToDiagnoseVideo` and/or `releaseMediaStream`.
- Call `stopToDiagnose` on early exit.
- Call `cleanup()` on route/page teardown.
````

</details>
