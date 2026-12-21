# プローブSDK高レベルシナリオ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/probe-sdk/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/probe-sdk/scenarios/high-level-scenarios.md`

# プローブSDK高レベルシナリオ

## 1) 会議の事前ジョインの準備ゲート

- プローブ診断を実行して、ミーティングSDKの参加ボタンを表示する。
- ブロックは、厳しい障害(メディアの許可、致命的なネットワークスコアなし)に参加します。
- 回復可能な障害のための指導および再試行パスを表示して下さい。

## 2) ビデオセッション品質予測者

- ビデオSDKセッションUXでPairプローブ結果を表示します。
- 機能チェックに基づいて、デフォルトのビデオ品質とレンダラパスを選択します。
- ネットワーク品質が悪いときに、オーディオファーストプロファイルに戻ります。

## 3) サポート/トリムの診断捕獲

- ヘルプデスクワークフローの最終診断レポートを収集します。
- 再生時間を短縮するためにチケットをサポートするためのレポートを添付します。
- ブラウザ/OSコホートによる既知のベースラインに対するレポートを比較します。

## 4) 管理された装置証明

- 承認されたブラウザ/デバイス行列間で自動チェックを実行します。
- パーシストパス/失敗スコアと機能サポートプロファイル。
- 認証出力を使用してエンドポイントポリシーとロールアウトをガイドします。

## 5) 事件対応検証

- アウトエイジ/パフォーマンスアラートの実行中に、影響を受けたジオからプローブテストを実行します。
- Zoom/サービスゾーンの経路問題からローカルデバイス障害を区別します。
- ネットワークおよびプロトコル固有の検索に基づくインシデント応答のルート。

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK High-Level Scenarios

## 1) Meeting Pre-Join Readiness Gate

- Run Probe diagnostics before showing Meeting SDK join button.
- Block join for severe failures (no media permissions, fatal network score).
- Show guidance and retry path for recoverable failures.

## 2) Video Session Quality Predictor

- Pair Probe results with Video SDK session UX.
- Choose default video quality and renderer path based on capability checks.
- Fall back to audio-first profile when network quality is poor.

## 3) Support/Triage Diagnostic Capture

- Collect final diagnostic report for helpdesk workflows.
- Attach report to support ticket to reduce reproduction time.
- Compare report against known-good baseline by browser/OS cohort.

## 4) Managed Device Certification

- Run automated checks across approved browser/device matrix.
- Persist pass/fail score and feature support profile.
- Use certification output to guide endpoint policy and rollout.

## 5) Incident Response Validation

- During outage/performance alerts, run Probe tests from affected geos.
- Distinguish local device failures from Zoom/service-zone path issues.
- Route incident response based on network and protocol-specific findings.
````

</details>
