# よくある問題

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/troubleshooting/common-issues.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/troubleshooting/common-issues.md`

# よくある問題

## 失敗や屋台を結合

- JWTトークン生成と有効期限を検証します。
- 設定フィールドの有効化は`sessionName`で、コンフィグフィールドへの参加が有効であることを確認します。
- `joinSession` 前に完了した SDK の init を検証します。

## SDK の初期化が失敗

- 確認 `domain: "zoom.us"`は、 `InitConfig` で使用されます。
- init/join前のランタイム許可を要求します(カメラ、マイク、Bluetoothは新しいAndroid上で接続します)。
- キャッチ `PlatformException` から `initSdk` ログとログ `code` , `message` と `details` .
- UI が矛盾するステータス(例えば、成功テキストが失敗として扱われる)を表示した場合、成功は SDK の定数と返された成功文字列の両方に対してチェックを正規化します。

## イベントコールバックは一貫して処理されない

- 重要なアクションの前にイベントリスナーを登録します。
- 複数のウィジェットでスキャッターされたリスナーを避けます。
- コールバックディスパッチを1つの州パスに一元化します。

## 媒体制御は矛盾する現われます

- 許可状態をチェック ( camera/mic/storage 必要な場所)。
- セッション再接続後のヘルパーの可用性をリセットします。
- イベント主導のステータス更新を使用し、UI の仮定を最適化しません。

## プラットフォーム固有の問題

- iOS/Android のネイティブ設定とパッケージバージョンのマッチを確認します。
- プラグイン/ネイティブバージョンが変更されると、クリーンなビルドを解除します。

## Android コンパイルエラー: `ZoomVideoSDKDelegate not found`

症状:

- 生成されたプラグインの登録に失敗したビルドを欠落させる`us.zoom.sdk.ZoomVideoSDKDelegate` 。

修正:

- ホストアプリモジュール(`android/app/build.gradle.kts`またはGradle Groovy等)でZoom Video SDK Androidの依存関係を追加し、ローカルプラグインパスの依存性を使用する場合でも。
- と再構築 `flutter clean` , `flutter pub get` , `flutter build apk --debug` .

## ADB接続の問題(物理デバイス)

- `adb devices`が空の場合、USB/Wireless デバッグが有効になっているか確認し、電話の信頼ホスト。
- ワイヤレスデバッグの場合、両方の手順を完了します。 `adb pair` それから `adb connect` .
- 接続が低下した場合は、`adb connect &lt;ip:connect-port>`を再実行し、`adb devices -l`で確認します。

---

<details>
<summary>原文を開く</summary>

````text
# Common Issues

## Join fails or stalls

- Validate JWT token generation and expiry.
- Ensure `sessionName` and join config fields are valid.
- Verify SDK init completed before `joinSession`.

## SDK initialization fails

- Confirm `domain: "zoom.us"` is used in `InitConfig`.
- Request runtime permissions before init/join (camera, microphone, Bluetooth connect on newer Android).
- Catch `PlatformException` from `initSdk` and log `code`, `message`, and `details`.
- If UI shows contradictory status (for example success text treated as failure), normalize success checks against both SDK constants and returned success strings.

## Event callbacks not handled consistently

- Register event listener before critical actions.
- Avoid scattered listeners in multiple widgets.
- Centralize callback dispatch into one state path.

## Media controls appear inconsistent

- Check permission states (camera/mic/storage where needed).
- Re-check helper availability after session reconnect.
- Use event-driven status updates, not optimistic UI assumptions.

## Platform-specific issues

- Confirm iOS/Android native setup and package versions match.
- Rebuild clean when plugin/native versions change.

## Android compile error: `ZoomVideoSDKDelegate not found`

Symptom:

- Build fails in generated plugin registration with missing `us.zoom.sdk.ZoomVideoSDKDelegate`.

Fix:

- Add Zoom Video SDK Android dependencies in the host app module (`android/app/build.gradle.kts` or Gradle Groovy equivalent), even when using local plugin path dependency.
- Rebuild with `flutter clean`, `flutter pub get`, and `flutter build apk --debug`.

## ADB connection issues (physical device)

- If `adb devices` is empty, verify USB/Wireless debugging is enabled and phone trusts host.
- For wireless debugging, complete both steps: `adb pair` then `adb connect`.
- If connection drops, rerun `adb connect <ip:connect-port>` and verify with `adb devices -l`.
````

</details>
