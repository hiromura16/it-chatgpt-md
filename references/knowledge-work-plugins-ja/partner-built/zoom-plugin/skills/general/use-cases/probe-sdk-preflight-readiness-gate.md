# プローブSDKのプリペイティゲート

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/probe-sdk-preflight-readiness-gate.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/probe-sdk-preflight-readiness-gate.md`

# プローブSDKのプリペイティゲート

デバイス、ブラウザ、ネットワークの問題を早期に検知するために、プローブSDKを使用する。

## 使用する場面

- 失敗した参加と品質が低下する体験を抑えたい。
- ミーティングSDKやビデオSDKのUXを起動する前に、クリアなpass/warn/failの決定が必要です。
- サポートワークフローのための構造化された診断が必要です。

## スキルチェーン

- [probe-sdk](../../probe-sdk/SKILL.ja.md)
- [zoom-meeting-sdk/web](../../meeting-sdk/web/SKILL.ja.md) または [zoom-video-sdk/web](../../video-sdk/web/SKILL.ja.md)
- [zoom-general](../SKILL.ja.md)

## 高レベルフロー

1. メディアの許可を要求し、デバイスを列挙します。
2. 選択したターゲットにされた診断を実行します mic/camera/speaker.
3. 包括的なネットワークプローブを実行し、最終報告書を収集します。
4. 準備ポリシーを適用します。 ( `allow` , `warn` , `block` ) 次の手順を提示.
5. 会議/セッションをポリシー許可時にのみ起動します。

## リスク

- レンダリング者とレポートスキーマは、バージョンを横断して漂流します。
- ブラウザは、時間とともに変更をサポートしました。
- 残留デバイス/ネットワークの使用による不完全なクリーンアップ。

## 関連資料

- [プローブ・SDKのランブック](../../probe-sdk/RUNBOOK.md)
- [プローブ・SDKトラブルシューティング](../../probe-sdk/troubleshooting/common-issues.md)

---

<details>
<summary>原文を開く</summary>

````text
# Probe SDK Preflight Readiness Gate

Use Probe SDK before user join/start flows to detect device, browser, and network issues early.

## When to Use

- You want to reduce failed joins and low-quality first-minute experiences.
- You need a clear pass/warn/fail decision before launching Meeting SDK or Video SDK UX.
- You need structured diagnostics for support workflows.

## Skill Chain

- [probe-sdk](../../probe-sdk/SKILL.md)
- [zoom-meeting-sdk/web](../../meeting-sdk/web/SKILL.md) or [zoom-video-sdk/web](../../video-sdk/web/SKILL.md)
- [zoom-general](../SKILL.md)

## High-Level Flow

1. Request media permissions and enumerate devices.
2. Run targeted diagnostics for selected mic/camera/speaker.
3. Run comprehensive network probe and collect final report.
4. Apply readiness policy (`allow`, `warn`, `block`) and present next steps.
5. Launch meeting/session only when policy permits.

## Risks

- Renderer and report schema drift across versions.
- Browser support changes over time.
- Incomplete cleanup causing residual device/network usage.

## See Also

- [probe-sdk runbook](../../probe-sdk/RUNBOOK.md)
- [probe-sdk troubleshooting](../../probe-sdk/troubleshooting/common-issues.md)
````

</details>
