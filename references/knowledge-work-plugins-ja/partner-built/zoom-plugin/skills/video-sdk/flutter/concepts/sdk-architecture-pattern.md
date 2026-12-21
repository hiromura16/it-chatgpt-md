# SDK 建築パターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/concepts/sdk-architecture-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/concepts/sdk-architecture-pattern.md`

# SDK 建築パターン

フラッタラッパーは、ヘルパー中心のAPIとイベントの定数を公開します。

## レイヤー

- コアプラットフォームラッパー( `ZoomVideoSdk`、プラットフォームチャネル)。
- セッションオブジェクトとユーザー/セッション状態モデル。
- ドメインヘルパー: audio/video/chat/share/recording/live transcription/phone/subsession.
- イベントチャンネル `ZoomVideoSdkEventListener` とりあえず `EventType` 定数。

## パターン

1. ヘルパー/セッションオブジェクトを解決します。
2. 呼び出し非同期メソッド。
3. イベントコールバックと状態遷移を処理する。
4. イベントペイロードからUI/storeを更新します。

## 設計指導

- イベント・ツー・ステート・マッピングを集中的に管理します。
- SDK の列/エラーをバージョン契約として扱う。
- より簡単なアップグレードのために、アダプターメソッドの後ろにヘルパー呼び出しを分離します。

---

<details>
<summary>原文を開く</summary>

````text
# SDK Architecture Pattern

Flutter wrapper exposes helper-centric APIs and event constants.

## Layers

- Core platform wrapper (`ZoomVideoSdk`, platform channel).
- Session object and user/session state models.
- Domain helpers: audio/video/chat/share/recording/live transcription/phone/subsession.
- Event channel via `ZoomVideoSdkEventListener` and `EventType` constants.

## Pattern

1. Resolve helper/session object.
2. Invoke async method.
3. Process event callback and state transitions.
4. Update UI/store from event payload.

## Design guidance

- Keep event-to-state mapping centralized.
- Treat SDK enums/errors as versioned contracts.
- Isolate helper calls behind adapter methods for easier upgrades.
````

</details>
