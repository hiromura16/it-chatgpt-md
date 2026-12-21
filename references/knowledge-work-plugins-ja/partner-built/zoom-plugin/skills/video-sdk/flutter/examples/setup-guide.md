# セットアップガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/examples/setup-guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/examples/setup-guide.md`

# セットアップガイド

## 0. フラッタとAndroidツーリングベースライン(Windows)

SDK配線の前にFlutterをインストールして検証します。

``````text
# 設置場所例
git clone https://github.com/flutter/flutter.git -b stable --depth 1 C:\users\dreamtcs\tools\flutter

# 認証
C:\users\dreamtcs\tools\flutter\bin\flutter.bat --version
C:\users\dreamtcs\tools\flutter\bin\flutter.bat doctor -v
``````

シェルでFlutterがPATHにない場合は、全てのコマンドに対してフル`flutter.bat`パスをフル使用してください。

## 1. パッケージをインストール

``````text
dependencies:
  flutter_zoom_videosdk: ^<version>
``````

``````text
flutter pub get
``````

## 2. SDKの初期化

``````text
final zoom = ZoomVideoSdk();
await zoom.initSdk(InitConfig(
  domain: 'zoom.us',
  enableLog: true,
));
``````

エラー文字列なしで init が失敗した場合は、UI ログで [`initSdk` を `PlatformException` の処理と表面 `code/message/details` にラップします。

## 3. 中心の前提条件

- フラッタとダートツールチェーンは、ラッパーバージョンと互換性があります。
- iOS/Android ネイティブ設定はパッケージの期待に合わせます。
- 映像SDK JWTの生成のためのバックエンドサービス

## 4. Androidのホストアプリの要件

- `minSdk` を `28` に、アプリモジュールで設定します。
- カメラとマイクのランタイム権限を追加します。(Bluetooth が適用可能であれば接続します)
- Java コンパイルが失敗した場合 `ZoomVideoSDKDelegate not found` 、アプリモジュールの依存関係にある Zoom Android のアーティファクトを追加します。

``````text
dependencies {
  implementation("us.zoom.videosdk:zoomvideosdk-core:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-videoeffects:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-annotation:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-whiteboard:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-broadcast-streaming:2.3.10")
}
``````

## 5. ADB 装置セットアップ(推奨される物理 Android)

エミュレータ起動が不安定な場合、実際の携帯電話で実行します。

``````text
# ペアリング(無線デバッグから)
adb pair <ip:pair-port> <pair-code>

# 接続(mDNS接続ポートから)
adb connect <ip:connect-port>
adb devices -l
``````

次に、アプリを実行します。

``````text
flutter run -d <device-id> --debug --no-resident
``````

## 6. 保安のベースライン

- アプリバンドでSDKの秘密を埋め込むことはありません。
- セッショントークンをサーバー側で発行する。
- SDK 呼び出し前に、すべてのセッション参加パラメータを検証します。

---

<details>
<summary>原文を開く</summary>

````text
# Setup Guide

## 0. Flutter and Android tooling baseline (Windows)

Install and verify Flutter before SDK wiring.

```bash
# install location example
git clone https://github.com/flutter/flutter.git -b stable --depth 1 C:\users\dreamtcs\tools\flutter

# verify
C:\users\dreamtcs\tools\flutter\bin\flutter.bat --version
C:\users\dreamtcs\tools\flutter\bin\flutter.bat doctor -v
```

If Flutter is not on PATH in your shell, use the full `flutter.bat` path for all commands.

## 1. Install package

```yaml
dependencies:
  flutter_zoom_videosdk: ^<version>
```

```bash
flutter pub get
```

## 2. Initialize SDK

```dart
final zoom = ZoomVideoSdk();
await zoom.initSdk(InitConfig(
  domain: 'zoom.us',
  enableLog: true,
));
```

If init fails without a clear error string, wrap `initSdk` with `PlatformException` handling and surface `code/message/details` in UI logs.

## 3. Core prerequisites

- Flutter and Dart toolchain compatible with wrapper version.
- iOS/Android native setup aligned with package expectations.
- Backend service for Video SDK JWT generation.

## 4. Android host app requirements

- Set `minSdk` to at least `28` in the app module.
- Add runtime permissions for camera and mic (plus Bluetooth connect where applicable).
- If Java compile fails with `ZoomVideoSDKDelegate not found`, add the Zoom Android artifacts in the app module dependencies:

```kotlin
dependencies {
  implementation("us.zoom.videosdk:zoomvideosdk-core:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-videoeffects:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-annotation:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-whiteboard:2.3.10")
  implementation("us.zoom.videosdk:zoomvideosdk-broadcast-streaming:2.3.10")
}
```

## 5. ADB device setup (physical Android recommended)

When emulator startup is unstable, run on a real phone:

```bash
# pairing (from Wireless debugging)
adb pair <ip:pair-port> <pair-code>

# connect (from mDNS connect port)
adb connect <ip:connect-port>
adb devices -l
```

Then run the app:

```bash
flutter run -d <device-id> --debug --no-resident
```

## 6. Security baseline

- Never embed SDK secret in app bundle.
- Issue short-lived session tokens server-side.
- Validate all session join parameters before SDK call.
````

</details>
