# プローブSDK 5分プリペイライトランブック

[総合目次](../../../../README.md) ｜ [Zoomの開発・連携](../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/RUNBOOK.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/RUNBOOK.md`

# プローブSDK 5分プリペイライトランブック

ディープデバッグの前にこれを使用してください。

## スキル Doc 標準ノート

- スキルのエントリーポイントは `SKILL.md` です。
- 必要なスキルファイルではなく、運用慣行(推奨)です。
- API/option ネーミングは、バージョンでドリフトできます。現在のプローブ SDK リファレンスから検証します。

## 1) 統合の表面を確認して下さい

- これを確認して下さいWeb診断は実行時間に会う/セッションの結合しません箱を使用します。
- デバイスチェック、ネットワークチェック、フル診断のみが必要なかどうかを確認します。
- レンダラーターゲット戦略(`video-tag`またはキャンバスベースのレンダラー)を確認します。

## 2) 必須入力を確かめて下さい

- コアプローブSDK診断にはZoomマーケットプレイス認証は必要ありません。
- デバイス ID は、明示的なオーディオ入力/出力およびカメラ診断のために必要です。
- 包括的なネットワーク診断のために、オプションのJS/WASM URLオーバーライド戦略を確認してください。

## 3) ライフサイクルの順序を確認して下さい

1. `requestMediaDevicePermission()`.
2. `requestMediaDevices()`.
3. `diagnoseAudio(...)` / `diagnoseVideo(...)`.
4. `startToDiagnose(jsUrl, wasmUrl, config, statsListener)`.
5. `stopToDiagnose*` とりあえず `cleanup()` 出口に。

## 4)イベント・ステータス処理の確認

- ライフサイクルの明示的なストリームを保ちます( `releaseMediaStream`)。
- 統計を軽量に保ち、UIスレッドのブロックを回避します。
- クリーンアップ前のパージスト最終報告書スナップショット。

## 5) クリーンアップの確認+アップグレードの姿勢

- ページのアンロード/ナビゲーションの前に常に活動的な診断を止めて下さい。
- レンダラーオプションのネーミングとレポートフィールド名をアップグレードで再チェックします。
- ブラウザの互換性を現在のドキュメントに対して再チェックします。

## 6) 速い調査

- 権限プロンプトが表示され、予想通りに解決します。
- デバイスリストには、期待されるものが含まれています microphone/speaker/camera.
- ビデオ診断は選択されたターゲットにレンダリングします。
- ネットワーク診断は統計情報および最終的なレポートを出します。

## 7) 速い決定の木

- メディア診断なし → 拒否または無担保なコンテキスト。
- ビデオ診断は、→ レンダリング/ターゲットの不一致または未サポートのレンダラータイプに失敗します。
- ネットワーク診断不完全 → timeout/domain/config ミスマッチ。
- スキーマの不一致を報告する → ドキュメントとインストールパッケージ間のバージョンドリフト。

## 8) ソースチェックポイント

### 公式ドキュメント

- https://developers.zoom.us/docs/probe-sdk/
- https://marketplacefront.zoom.us/sdk/probe/index.html

### リポジトリの未加工ドキュメント

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/probe-sdk/`
- `tools/zoom-crawler/raw-docs/marketplacefront.zoom.us/sdk/probe/`

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK 5-Minute Preflight Runbook

Use this before deep debugging.

## Skill Doc Standard Note

- Skill entrypoint is `SKILL.md`.
- This runbook is an operational convention (recommended), not a required skill file.
- API/option naming can drift by version; validate against current Probe SDK reference.

## 1) Confirm Integration Surface

- Confirm this is a web diagnostics use case, not meeting/session join runtime.
- Confirm whether you need only device checks, only network checks, or full diagnostics.
- Confirm renderer target strategy (`video-tag` or canvas-based renderer).

## 2) Confirm Required Inputs

- No Zoom Marketplace credentials are required for core Probe SDK diagnostics.
- Device IDs are required for explicit audio input/output and camera diagnostics.
- For comprehensive network diagnostics, verify optional JS/WASM URL override strategy.

## 3) Confirm Lifecycle Order

1. `requestMediaDevicePermission()`.
2. `requestMediaDevices()`.
3. `diagnoseAudio(...)` / `diagnoseVideo(...)`.
4. `startToDiagnose(jsUrl, wasmUrl, config, statsListener)`.
5. `stopToDiagnose*` and `cleanup()` on exit.

## 4) Confirm Event/State Handling

- Keep stream lifecycle explicit (`releaseMediaStream`).
- Keep stats callback lightweight and avoid blocking UI thread.
- Persist final report snapshot before cleanup.

## 5) Confirm Cleanup + Upgrade Posture

- Always stop active diagnostics before page unload/navigation.
- Re-check renderer option naming and report field names on upgrades.
- Re-check browser compatibility assumptions against current docs.

## 6) Quick Probes

- Permissions prompt appears and resolves expectedly.
- Devices list includes expected microphone/speaker/camera.
- Video diagnostic renders to selected target.
- Network diagnostic emits stats and final report.

## 7) Fast Decision Tree

- No media diagnostics -> permissions denied or insecure context.
- Video diagnostics fail -> renderer/target mismatch or unsupported renderer type.
- Network diagnostic incomplete -> timeout/domain/config mismatch.
- Report schema mismatch -> version drift between docs and installed package.

## 8) Source Checkpoints

### Official docs

- https://developers.zoom.us/docs/probe-sdk/
- https://marketplacefront.zoom.us/sdk/probe/index.html

### Raw docs in repo

- `tools/zoom-crawler/raw-docs/developers.zoom.us/docs/probe-sdk/`
- `tools/zoom-crawler/raw-docs/marketplacefront.zoom.us/sdk/probe/`
````

</details>
