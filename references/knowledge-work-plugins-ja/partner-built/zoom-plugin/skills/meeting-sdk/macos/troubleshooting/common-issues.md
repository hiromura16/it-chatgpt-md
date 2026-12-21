# macOSの共通問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/macos/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/macos/troubleshooting/common-issues.md`

# macOSの共通問題

## 1. フローエラーの結合/起動

- 署名の新鮮さと役割を検証します。
- ミーティング識別子とパスコードマッピングを確認します。
- 起動パスのホストトークン( `ZAK`)を検証します。

## 2. コールバックギャップを解消

- 機能使用前に、退役/制御回路の登録が行われることを確認します。
- セッションのライフサイクルを通して、コーディネーター/サービスオブジェクトを強く参照してください。

## 3. 注文のUIの回帰

- デフォルト UI は、カスタムレイヤーの問題を分離するためにも機能します。
- SDK のアップグレード後にレンダーと機能制御子の依存関係を再度チェックします。

## 4. バージョンの漂流

- ブレイクアウト、共有、アノテーション、AIコンパニオンモジュールに関する機能レベルのテストを再実行します。
- 変更または新しく要求されたインターフェイスのための API 参照のマップを比較します。

---

<details>
<summary>原文を開く</summary>

````text
# macOS Common Issues

## 1. Join/start flow errors

- Validate signature freshness and role.
- Confirm meeting identifier and passcode mapping.
- Validate host token (`ZAK`) for start path.

## 2. Delegate callback gaps

- Ensure delegate/controller registration happens before feature usage.
- Keep coordinator/service objects strongly referenced through session lifecycle.

## 3. Custom UI regressions

- Verify default UI still works to isolate custom layer issues.
- Re-check rendering and feature-controller dependencies after SDK upgrades.

## 4. Version drift

- Re-run feature-level tests on breakout, share, annotation, and AI companion modules.
- Compare API reference map for renamed or newly required interfaces.
````

</details>
