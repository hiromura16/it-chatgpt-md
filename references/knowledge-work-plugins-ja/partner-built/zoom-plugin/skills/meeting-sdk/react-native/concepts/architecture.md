# 建築設計

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/architecture.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/concepts/architecture.md`

# 建築設計

React NativeパッケージはネイティブミーティングSDKの周りのラッパーです。

## レイヤー

- JS API レイヤー: `@zoom/meetingsdk-react-native`
- コンテキスト/ホックレイヤー: `ZoomSDKProvider` , `useZoom`
- ネイティブモジュールレイヤー: `RNZoomSDK` (iOS Obj-C、Android Java)
- ネイティブSDKレイヤー:MobileRTC(iOS)とZoomSDK(Android)

## こんなことなぜ

- Wrapper は、ネイティブ SDK バージョンが独自に進化しながら、JS のシグネチャを変更できます。
- プラットフォーム固有のオプション(`logSize`Android、 `bundleResPath` iOS)です。
- ネイティブからの数値エラーコードはプラットフォームのドキュメントで解釈する必要があります。

---

<details>
<summary>原文を開く</summary>

````text
# Architecture

The React Native package is a wrapper around native Meeting SDKs.

## Layers

- JS API layer: `@zoom/meetingsdk-react-native`
- Context/hook layer: `ZoomSDKProvider`, `useZoom`
- Native module layer: `RNZoomSDK` (iOS Obj-C, Android Java)
- Zoom native SDK layer: MobileRTC (iOS) and ZoomSDK (Android)

## Why this matters

- Wrapper updates can change JS signatures while native SDK versions evolve independently.
- Some options are platform-specific (`logSize` Android, `bundleResPath` iOS).
- Numeric error codes from native must be interpreted by platform docs.
````

</details>
