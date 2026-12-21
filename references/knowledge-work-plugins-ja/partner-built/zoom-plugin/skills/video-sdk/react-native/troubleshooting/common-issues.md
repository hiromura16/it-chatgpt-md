# よくある問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/troubleshooting/common-issues.md`

# よくある問題

## セッション参加が失敗する

- JWTトークンのフォーマット/有効期限およびクレームを検証します。
- 参加前にSDKの起動/改善設定を完成させます。
- 設定フィールドとネーミング()の有効化 `userName` 対決 `username` バージョンによる不一致

## イベントコールバックは矛盾する

- リスナーを登録して、可能な場所に参加してください。
- 複数の画面でリスナーを複製しないでください。
- アンインストール/アンマウント解除を確実にします。

## ヘルパーメソッドは、予期しないエラーを返す

- ヘルパー呼び出しのセッションの事前条件を確認します。
- モバイルOSの許可状態をリセットします。
- 診断用の地図とログエラー列。

## プラットフォーム構築/実行時間の問題

- React ネイティブ + パッケージバージョンの互換性を確認します。
- パッケージ変更後のPod/gradleの依存関係を再インストールします。
- ネイティブブリッジファイルとリンクされたバイナリを検証します。

## アンドロイドネイティブビルドは、Windowsのディープパスで失敗します

症状:

- ネイティブモジュールでのCMake/Gradleの失敗(例えば、繰り返して `build.ninja` 汚れ/再生不良)。

修正:

- プロジェクトをショートパスに移動(例 `C:\temp\rn-video-sdk-example` )。
- より短いパスからAndroidのアーティファクトをクリーンアップし、再構築します。

## 地下鉄のエラー:解決できません `@zoom/react-native-videosdk`

症状:

- 赤いスクリーンの `src/App.tsx` または起動バンドル:モジュールが見つかりません。

根本原因:

- コピーされたプロジェクトレイアウトで解決しない相対ローカルリンク( `../`)への依存点。

修正:

- 公開パッケージ版(例 `@zoom/react-native-videosdk@2.4.5`)をピン/インストールします。
- ノードモジュールを再インストールし、メトロを再起動します。

## RN CLI で検出されない Android SDK/adb

- 有効で`android/local.properties`を追加 `sdk.dir` .
- `ANDROID_HOME` , `ANDROID_SDK_ROOT` , PATH ( `platform-tools` ) は、シェルの実行中に設定されていることを確認します。 `react-native run-android` .

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

## Session join fails

- Validate JWT token format/expiry and claims.
- Ensure SDK init/provider setup completed before join.
- Validate join config fields and naming (`userName` vs `username` mismatch by version).

## Event callbacks appear inconsistent

- Register listeners before join where possible.
- Avoid duplicate listeners in multiple screens.
- Ensure cleanup/unsubscribe on unmount.

## Helper methods return errors unexpectedly

- Confirm in-session preconditions for helper calls.
- Re-check permission state on mobile OS.
- Map and log error enums for diagnosis.

## Platform build/runtime issues

- Verify React Native + package version compatibility.
- Reinstall pods/gradle dependencies after package changes.
- Validate native bridge files and linked binaries.

## Android native build fails on Windows deep paths

Symptom:

- CMake/Gradle failures in native modules (for example repeated `build.ninja` dirty/regeneration failures).

Fix:

- Move project to a short path (example `C:\temp\rn-video-sdk-example`).
- Clean Android artifacts and rebuild from the shorter path.

## Metro error: cannot resolve `@zoom/react-native-videosdk`

Symptom:

- Red screen in `src/App.tsx` or startup bundle: module cannot be found.

Root cause:

- Dependency points to a relative local link (`../`) that does not resolve in copied project layout.

Fix:

- Pin/install published package version (example `@zoom/react-native-videosdk@2.4.5`).
- Reinstall node modules and restart Metro.

## Android SDK/adb not detected by RN CLI

- Add `android/local.properties` with valid `sdk.dir`.
- Ensure `ANDROID_HOME`, `ANDROID_SDK_ROOT`, and PATH (`platform-tools`) are set in the shell running `react-native run-android`.
````

</details>
