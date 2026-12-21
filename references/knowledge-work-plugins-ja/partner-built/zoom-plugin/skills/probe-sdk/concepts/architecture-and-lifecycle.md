# プローブSDKアーキテクチャとライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/concepts/architecture-and-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/concepts/architecture-and-lifecycle.md`

# プローブSDKアーキテクチャとライフサイクル

## 目的

プローブSDKは、リアルタイムメディアが起動する前に1つの質問に答えます。
- `Can this user/device/network support an acceptable experience?`

## 建築モデル

``````text
ユーザーブラウザ
  -> プローブSDK(プローブ、レポーター)
     -> メディア API(権限/デバイス)
     → レンダリングパス(ビデオタグ/ WebGL / WebGL2 / WebGPU)
     -> ネットワークプロービングランタイム(JS/WASM+ドメインエンドポイント)
  →診断統計局+最終報告書
  → UIのgating決定(参加/警告/ブロック)
``````

## ライフサイクルワークフロー

1. 初期化
- `const prober = new Prober()`
- `const reporter = new Reporter()`(スタンドアローン機能/バシリレポートはオプション)

2. 許可とデバイス
- `requestMediaDevicePermission({ audio: true, video: true })`
- `requestMediaDevices()`

3. ターゲットを絞られた診断
- `diagnoseAudio(inputConstraints, outputConstraints, duration)`
- `diagnoseVideo(constraints, { rendererType, target })`

4. 包括的な診断
- `startToDiagnose(jsUrl, wasmUrl, config, statsListener)`
- ライブ統計をストリームし、最終レポートのペイロードを待ちます

5. 涙と清掃
- `stopToDiagnose()` / `stopToDiagnoseVideo(stream?)`
- `releaseMediaStream(stream)`
- `cleanup()`

## 準備方針の口径測定

- 読み続けたいポリシー製品固有のバージョン(例: `policy_version=2026-02` )。
- 出力信号ごとの明示的なしきい値を定義します。 ( `allow` , `warn` , `block` ) のための network/audio/video 結果.
- プローブSDKをアップグレードしたり、ブラウザサポートベースラインを変更したりするとポリシーのしきい値を再較正します。
- 最終報告書でログポリシーバージョンを編集し、決定書を再現できます。

## データモデルノート

典型的な最終的なレポートは下記のものを含んでいます:
- ネットワーク診断結果
- 基本情報項目
- 対応機能エントリ

フィールド名はバージョンによって異なる場合があります() `basicInfo` 対決 `basicInfoEntries` , `supportedFeatures` 対決 `featureEntries` )、バージョンアウェアアダプタが推奨されます。

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Architecture and Lifecycle

## Purpose

Probe SDK answers one question before real-time media starts:
- `Can this user/device/network support an acceptable experience?`

## Architecture Model

```text
User Browser
  -> Probe SDK (Prober, Reporter)
     -> Media APIs (permissions/devices)
     -> Renderer path (video tag / WebGL / WebGL2 / WebGPU)
     -> Network probing runtime (JS/WASM + domain endpoint)
  -> Diagnostic stats stream + final report
  -> UI gating decision (allow join / warn / block)
```

## Lifecycle Workflow

1. Initialize
- `const prober = new Prober()`
- `const reporter = new Reporter()` (optional for standalone feature/basic reports)

2. Permissions and devices
- `requestMediaDevicePermission({ audio: true, video: true })`
- `requestMediaDevices()`

3. Targeted diagnostics
- `diagnoseAudio(inputConstraints, outputConstraints, duration)`
- `diagnoseVideo(constraints, { rendererType, target })`

4. Comprehensive diagnostics
- `startToDiagnose(jsUrl, wasmUrl, config, statsListener)`
- stream live stats and wait for final report payload

5. Tear-down and cleanup
- `stopToDiagnose()` / `stopToDiagnoseVideo(stream?)`
- `releaseMediaStream(stream)`
- `cleanup()`

## Readiness Policy Calibration

- Keep readiness policy product-specific and versioned (for example, `policy_version=2026-02`).
- Define explicit thresholds per output signal (`allow`, `warn`, `block`) for network/audio/video outcomes.
- Recalibrate policy thresholds whenever upgrading Probe SDK or changing browser support baseline.
- Log policy version with each final report so support can reproduce decisions.

## Data Model Notes

Typical final report includes:
- network diagnostic result
- basic info entries
- supported feature entries

Field naming may vary by version (`basicInfo` vs `basicInfoEntries`, `supportedFeatures` vs `featureEntries`), so version-aware adapters are recommended.
````

</details>
