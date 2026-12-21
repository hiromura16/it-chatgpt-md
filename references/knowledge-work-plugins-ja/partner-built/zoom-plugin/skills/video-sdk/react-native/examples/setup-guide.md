# セットアップガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/examples/setup-guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/examples/setup-guide.md`

# セットアップガイド

## 1. パッケージをインストール

``````text
npm install @zoom/react-native-videosdk
``````

## 2. 提供者とアプリを包みます

``````text
<ZoomVideoSdkProvider
  config={{
    domain: 'zoom.us',
    enableLog: true,
    appGroupId: '<ios-app-group-if-needed>',
  }}
>
  <App />
</ZoomVideoSdkProvider>
``````

## 3. プラットホームのベースライン

- パッケージのドキュメントからAndroid/iOSネイティブ前提条件を設定。
- ネイティブ/ツールチェーンの互換性を、ラッパーバージョンで確実に確認します。
- セッションに参加する前に、バックエンドJWT署名エンドポイントを実行します。

## 4. アンドロイドはWindows上の安定性を造ります

- Android ビルドの短いワークスペースパス (例: `C:\temp\rn-video-sdk-example` ) を優先します。
- ディープネストされたパスは、ネイティブのCMake/Gradleの不安定性(例えば、レイヤビルドツリーを再利用し、 `build.ninja`再生を繰り返す)を引き起こすことができます。

## 5. CLI のアンドロイド SDK 配線

- SDK のダイアに `android/local.properties` ポイントを必ず確認してください。

``````text
sdk.dir=C\:\\Users\\<user>\\AppData\\Local\\Android\\Sdk
``````

- シェル駆動の実行のために、, 輸出/セット Android env vars 前 `react-native run-android` :
  - `ANDROID_HOME`
  - `ANDROID_SDK_ROOT`
  - `PATH` 含まれるもの `platform-tools`

## 6. コピーされたサンプル プロジェクトのための依存性ピン留め

- SDK ソースからプロジェクトをコピーした場合、親パッケージがその正確な場所に存在しない限り、ローカルの相対的な依存性( `"@zoom/react-native-videosdk": "../"`)を保持しないでください。
- 地下鉄の解像度の失敗を避けるために、具体的バージョンを代わりに(例 `@zoom/react-native-videosdk@2.4.5`)ピン/インストールします。

## 7. 保安のベースライン

- モバイルアプリからビデオSDKの秘密を守ってください。
- セッション/ユーザーコンテキストごとに、ショート・ライブの JWTs を使用します。
- 受信セッションの有効化は、サーバー側で入力します。

---

<details>
<summary>原文を開く</summary>

````text
# Setup Guide

## 1. Install package

```bash
npm install @zoom/react-native-videosdk
```

## 2. Wrap app with provider

```tsx
<ZoomVideoSdkProvider
  config={{
    domain: 'zoom.us',
    enableLog: true,
    appGroupId: '<ios-app-group-if-needed>',
  }}
>
  <App />
</ZoomVideoSdkProvider>
```

## 3. Platform baseline

- Configure Android/iOS native prerequisites from package docs.
- Ensure React Native/toolchain compatibility with wrapper version.
- Implement backend JWT signing endpoint before session join.

## 4. Android build stability on Windows

- Prefer a short workspace path for Android builds (example: `C:\temp\rn-video-sdk-example`).
- Deep nested paths can trigger native CMake/Gradle instability (for example reanimated build trees and repeated `build.ninja` regeneration).

## 5. Android SDK wiring for CLI runs

- Ensure `android/local.properties` points to your SDK dir:

```properties
sdk.dir=C\:\\Users\\<user>\\AppData\\Local\\Android\\Sdk
```

- For shell-driven runs, export/set Android env vars before `react-native run-android`:
  - `ANDROID_HOME`
  - `ANDROID_SDK_ROOT`
  - `PATH` includes `platform-tools`

## 6. Dependency pinning for copied sample projects

- If project was copied from SDK sources, do not keep local relative dependency (`"@zoom/react-native-videosdk": "../"`) unless parent package exists at that exact location.
- Pin/install a concrete version instead (example `@zoom/react-native-videosdk@2.4.5`) to avoid Metro resolution failures.

## 7. Security baseline

- Keep Video SDK secret out of mobile app.
- Use short-lived JWTs per session/user context.
- Validate incoming session inputs server-side.
````

</details>
