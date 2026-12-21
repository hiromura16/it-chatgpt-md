# バージョンドリフトのご案内

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/troubleshooting/version-drift.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/troubleshooting/version-drift.md`

# バージョンドリフトのご案内

ラップパーとネイティブSDKが進化するので、

- 各ラッパーアップグレードのオプション名をリコンビエントします。
- 返された数値ミーティングコードをバージョンアップした行動として扱います。
- SDK のバインド後の結合とホスト起動フローの両方を再テストします。
- プラットフォーム固有のフラグ(Android/iOS)を別々に検証します。
- React ネイティブフレームワークの互換性ウィンドウと Expo サポートステータスを Reconfirm に変更します。

アップグレードチェックリスト:

1. バージョン間での`src/native/ZoomSDK.ts` APIタイプを比較します。
2. Android `RNZoomSDKModule.java`オプションのマッピングを比較します。
3. iOSの比較 `RNZoomSDK.m` auth/join/start 実装.
4. 煙テストを再起動: init -> isInitialized → 参加/スタート -> cleanup.
5. ドキュメントからAndroid/iOSのセットアップ要件を無効化(権限、最小限/ターゲットSDK、Pod /gradleノート)。

---

<details>
<summary>原文を開く</summary>

````text
# Version Drift Guidance

Because wrapper and native SDKs evolve:

- Reconfirm option names on each wrapper upgrade.
- Treat returned numeric meeting codes as versioned behavior.
- Re-test both join and host-start flows after SDK bump.
- Validate platform-specific flags (Android/iOS) separately.
- Reconfirm React Native framework compatibility window and Expo support status.

Upgrade checklist:

1. Compare `src/native/ZoomSDK.ts` API types between versions.
2. Compare Android `RNZoomSDKModule.java` option mapping.
3. Compare iOS `RNZoomSDK.m` auth/join/start implementations.
4. Re-run smoke tests: init -> isInitialized -> join/start -> cleanup.
5. Re-validate Android/iOS setup requirements from docs (permissions, min/target SDK, pod/gradle notes).
````

</details>
