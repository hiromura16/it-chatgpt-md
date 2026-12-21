# セットアップガイド

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/setup-guide.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/examples/setup-guide.md`

# セットアップガイド

## 1. パッケージをインストール

``````text
npm install @zoom/meetingsdk-react-native
``````

## 2. 文書化されたサポート境界を尊重します

- React ネイティブ サポートは現在文書化されています。 `0.75.4` .
- 現在は未対応です。
- docsからAndroidベースライン: `minSdkVersion = 26` , `targetSdkVersion = 35` .

## 3. プラットフォームSDKのバージョンを一直線化

- このラッパーは、すべてのワークフローでネイティブのiOS/Android Meeting SDK のアーティファクトをバンドルしません。
- ラップパーとネイティブミーティングSDKのバージョンを揃えた状態に保ちます。
- 古いラッパーバージョン(pre- `6.4.5` )では、docs はネイティブ SDK のプレースメントを手動で行う必要があります。

## 4. 提供者を初期化

``````text
import { ZoomSDKProvider } from '@zoom/meetingsdk-react-native';

<ZoomSDKProvider
  config={{
    jwtToken: '<MEETING_SDK_JWT>',
    domain: 'zoom.us',
    enableLog: true,
    logSize: 5,
  }}
>
  <App />
</ZoomSDKProvider>
``````

## 5. プラットホームの前提条件

- Android: Zoom会議SDKの依存性をグラデルと必須権限に含めます。
- iOS: Podfileとフレームワークのセットアップがパッケージの期待に整列されていることを確認してください。

参照してください [アンドロイドセットアップ](../references/android-setup.md) と [iOS セットアップ](../references/ios-setup.md) .

---

<details>
<summary>原文を開く</summary>

````text
# Setup Guide

## 1. Install package

```bash
npm install @zoom/meetingsdk-react-native
```

## 2. Respect documented support boundaries

- React Native support currently documented up to `0.75.4`.
- Expo is currently not supported.
- Android baseline from docs: `minSdkVersion = 26`, `targetSdkVersion = 35`.

## 3. Align platform SDK versions

- This wrapper does not bundle native iOS/Android Meeting SDK artifacts for all workflows.
- Keep wrapper and native Meeting SDK versions aligned.
- For older wrapper versions (pre-`6.4.5`), docs note manual native SDK placement may be required.

## 4. Initialize provider

```tsx
import { ZoomSDKProvider } from '@zoom/meetingsdk-react-native';

<ZoomSDKProvider
  config={{
    jwtToken: '<MEETING_SDK_JWT>',
    domain: 'zoom.us',
    enableLog: true,
    logSize: 5,
  }}
>
  <App />
</ZoomSDKProvider>
```

## 5. Platform prerequisites

- Android: include Zoom Meeting SDK dependency in gradle and required permissions.
- iOS: ensure Podfile and framework setup are aligned with package expectations.

See [Android Setup](../references/android-setup.md) and [iOS Setup](../references/ios-setup.md).
````

</details>
