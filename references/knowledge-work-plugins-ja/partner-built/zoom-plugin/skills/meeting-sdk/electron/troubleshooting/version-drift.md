# バージョンドリフト

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/electron/troubleshooting/version-drift.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/electron/troubleshooting/version-drift.md`

# バージョンドリフト

依存関係の漂流にエレクトロンSDKの統合は敏感です。

## ドリフトベクトル

- 電子ランタイムのアップグレード
- Node ABIの変更
- ネイティブアドオンコンパイラツールチェーンの変更
- SDK のラッパーパッケージの更新

## 制御戦略

1. ピンテスト済み 電子+SDKバージョン。
2. プロジェクト ドキュメントの互換性行列をキープします。
3. 実行時間ごとにテストを再構築し、煙を吸う。
4. コールバック/エラーコードの回帰テストを実行します join/start/audio/video/share.

---

<details>
<summary>原文を開く</summary>

````text
# Version Drift

Electron SDK integrations are sensitive to dependency drift.

## Drift vectors

- Electron runtime upgrades
- Node ABI changes
- Native addon compiler toolchain changes
- Meeting SDK wrapper package updates

## Control strategy

1. Pin tested Electron + SDK versions.
2. Keep a compatibility matrix in your project docs.
3. Rebuild and smoke test on every runtime change.
4. Run callback/error-code regression tests for join/start/audio/video/share.
````

</details>
