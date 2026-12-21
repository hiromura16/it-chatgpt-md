# React ネイティブミーティングのエンベッド

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/react-native-meeting-embed.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/react-native-meeting-embed.md`

# React ネイティブミーティングのエンベッド

React Native で構築されたモバイルアプリ内でZoom会議が必要な場合は、このフローを使用します。

## 使用する場面

- iOS/Androidアプリは、React Native を利用しています。
- Zoom会議の参加/スタートをアプリナビゲーションで必要
- Zoom会議SDK UIをReact Native wrapperから、カスタムビデオスタックではなく、

## スキルチェーン

1. [meeting-sdk/react-native](../../meeting-sdk/react-native/SKILL.ja.md) ラップパー API およびプラットフォームのセットアップ
2. [zoom-oauth](../../oauth/SKILL.ja.md) バックエンドトークン処理(SDK JWT と ZAK)

## 典型的な流れ

1. モバイルクライアント向けSDK JWTのバックエンド問題
2. SDKを初期化 `initSDK` .
3. 参加申し込みは`joinMeeting`(アテンディー)で、または`startMeeting`(ホスト+ザック)で開始します。
4. アプリは、ライフサイクルと通話を会議する `cleanup` 涙の間に。

## 参考資料

- [SDK React ネイティブスキルを会議](../../meeting-sdk/react-native/SKILL.ja.md)
- [Auth とトークンモデル](../../meeting-sdk/react-native/concepts/auth-and-token-model.md)
- [会議パターンに参加する](../../meeting-sdk/react-native/examples/join-meeting-pattern.md)

---

<details>
<summary>原文を開く</summary>

````text
# React Native Meeting Embed

Use this flow when you need Zoom meetings inside a mobile app built with React Native.

## When to Use

- iOS/Android app already uses React Native
- You need Zoom meeting join/start inside app navigation
- You want Zoom Meeting SDK UI from React Native wrapper, not a custom video stack

## Skill Chain

1. **[meeting-sdk/react-native](../../meeting-sdk/react-native/SKILL.md)** for wrapper APIs and platform setup
2. **[zoom-oauth](../../oauth/SKILL.md)** for backend token handling (SDK JWT and ZAK)

## Typical Flow

1. Backend issues SDK JWT for mobile client.
2. App initializes SDK with `initSDK`.
3. App joins by `joinMeeting` (attendee) or starts by `startMeeting` (host + ZAK).
4. App handles meeting lifecycle and calls `cleanup` during teardown.

## References

- [Meeting SDK React Native Skill](../../meeting-sdk/react-native/SKILL.md)
- [Auth and Token Model](../../meeting-sdk/react-native/concepts/auth-and-token-model.md)
- [Join Meeting Pattern](../../meeting-sdk/react-native/examples/join-meeting-pattern.md)
````

</details>
