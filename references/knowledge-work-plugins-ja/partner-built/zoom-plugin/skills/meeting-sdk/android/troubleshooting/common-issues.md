# Androidの一般的な問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/android/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/android/troubleshooting/common-issues.md`

# Androidの一般的な問題

## 1. 成功する、すぐに失敗する参加

- 署名の新鮮さと役割の矯正を確認します。
- 会議番号/パスコードが正確な値であることを確認します。
- authパスがjoin/startパス(attendee対ホスト)と整列することを確認します。

## 2. サンプルで動作し、アプリ内で失敗

- 明示的な権限と ProGuard/R8 のルールを比較します。
- 衝突のGradle依存グラフを比較します。
- ライフサイクルの所有権(アクティビティ・リレーション・ハンドリング)を確認します。

## 3. 注文のUIの安定性

- デフォルトUIパーティーを最初に検証します。
- レンダリング操作の前にイベント登録注文を再チェックします。
- null/late ユーザストリーム参照に対するガード。

## 4. 版の漂流の破損

- ピン留めされたSDKバージョンから再構築します。
- API リファレンスマップで名前変更されたインターフェイスを再訪します。
- アップグレード後のテストブレイクアウト、生データ、および高度な機能モジュール。

---

<details>
<summary>原文を開く</summary>

````text
# Android Common Issues

## 1. Init succeeds, join fails immediately

- Verify signature freshness and role correctness.
- Confirm meeting number/passcode are exact values.
- Confirm auth path aligns with join/start path (attendee vs host).

## 2. Works in sample, fails in app

- Compare manifest permissions and ProGuard/R8 rules.
- Compare Gradle dependency graph for collisions.
- Confirm lifecycle ownership (Activity recreation handling).

## 3. Custom UI instability

- Validate default UI parity first.
- Re-check event registration ordering before rendering operations.
- Guard against null/late user stream references.

## 4. Version drift breakage

- Rebuild against pinned SDK version.
- Revisit renamed interfaces in API reference map.
- Re-test breakout, raw data, and advanced feature modules after upgrade.
````

</details>
