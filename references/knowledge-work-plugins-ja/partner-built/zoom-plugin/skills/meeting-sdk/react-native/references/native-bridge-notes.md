# ネイティブブリッジノート

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/native-bridge-notes.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/meeting-sdk/react-native/references/native-bridge-notes.md`

# ネイティブブリッジノート

## アンドロイド橋

- ご使用の `ZoomSDK.initialize(...)` と `wrapperType = 2` 。
- `joinMeeting` 数値結果コードを解決する `startMeeting`
- ライフサイクルのホックを露出しますが、イベントエミッタリストは現在ブリッジで空です。

## iOSブリッジ

- `MobileRTC` + auth サービス ( `sdkAuth` JWT で) を初期化します。
- `joinMeeting` / `startMeeting` ネイティブミーティングサービスメソッドを呼び出し、約束を解決/拒否します。

## 実用的なインプリケーション

現在、ラッパーはコマンドベース API として機能し、クロスプラットフォームイベントの露出を制限しています。コマンド結果やネイティブUIトランジションに関するアプリレベルのステート処理を構築します。

---

<details>
<summary>原文を開く</summary>

````text
# Native Bridge Notes

## Android bridge

- Uses `ZoomSDK.initialize(...)` with `wrapperType = 2`.
- `joinMeeting` and `startMeeting` resolve numeric result codes.
- Exposes lifecycle hooks but event emitter list is currently empty in bridge.

## iOS bridge

- Initializes `MobileRTC` + auth service (`sdkAuth` with JWT).
- `joinMeeting`/`startMeeting` call native meeting service methods and resolve/reject promises.

## Practical implication

The wrapper currently behaves as command-based API with limited cross-platform event exposure. Build app-level state handling around command results and native UI transitions.
````

</details>
