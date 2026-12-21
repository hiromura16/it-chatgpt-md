# SDK 建築パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/concepts/sdk-architecture-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/concepts/sdk-architecture-pattern.md`

# SDK 建築パターン

wrapper は、provider/context +ヘルパーオブジェクトを使用します。

## 構造:

- `ZoomVideoSdkProvider` ブーツストラップSDKのライフサイクル。
- `useZoom()` / ハンドラはヘルパーモジュールを明示します。
- ヘルパーは、セッション、ユーザー、オーディオ、ビデオ、共有、チャット、録音、トランスクリプション、電話、CRC、アノテーション、およびサブセッションを含みます。
- `useSdkEventListener` + `EventType` パワーイベント主導のステート更新。

## パターン

1. コンテキストからヘルパーを解決します。
2. ヘルパー API を呼び出す。
3. イベントコールバックを処理します。
4. UI/store の更新

## ガイド

- イベント処理ロジックを一元化します。
- ヘルパーの戻りコードをバージョン契約として扱います。
- 能力チェックの背後にある高度なヘルパーを監視できます。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Architecture Pattern

The wrapper uses provider/context + helper objects.

## Structure

- `ZoomVideoSdkProvider` bootstraps SDK lifecycle.
- `useZoom()` / handler exposes helper modules.
- Helpers include session, user, audio, video, share, chat, recording, transcription, phone, CRC, annotation, and subsession.
- `useSdkEventListener` + `EventType` power event-driven state updates.

## Pattern

1. Resolve helper from context.
2. Call helper API.
3. Handle event callback.
4. Update UI/store.

## Guidance

- Centralize event handling logic.
- Treat helper return codes as versioned contracts.
- Guard advanced helpers behind capability checks where possible.
````

</details>
