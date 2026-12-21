# Unity共通の問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/unity/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/unity/troubleshooting/common-issues.md`

# Unity共通の問題

## ネイティブのドキュメントから API を欠く

- Unity のラッパーリファレンスに API が存在していることを確認してください。ネイティブ SDK ドキュメントだけでなく、API は存在します。
- 支持されていないラッパー機能のフォールバックロジックを実行します。

## 参加・セッションイベントの問題

- トークンの有効性とラッパーイベントのバインディング順を確認します。
- シーンのライフサイクルがアクティブなハンドラをドロップしないことを確認してください。

## プラットフォーム構築権限の問題

- ターゲットプラットフォーム構築の設定でマイク/カメラの許可を確認します。
- 新鮮な許可プロンプトでクリーンデバイスを再テストします。

## レンダリング/状態の不一致

- SDKイベントからシーンの状態を同期させるようにします。
- 参加者オブジェクトを退去/再結合トランジションにリセットします。

---

<details>
<summary>原文を開く</summary>

````text
# Unity Common Issues

## Missing API from native docs

- Confirm API exists in Unity wrapper reference, not just native SDK docs.
- Implement fallback logic for unsupported wrapper features.

## Join/session event issues

- Verify token validity and wrapper event binding order.
- Ensure scene lifecycle does not drop active handlers.

## Platform build permission problems

- Confirm microphone/camera permissions for target platform build settings.
- Re-test on clean devices with fresh permission prompts.

## Rendering/state mismatch

- Keep scene state synchronized from SDK events.
- Reset participant objects on leave/rejoin transitions.
````

</details>
