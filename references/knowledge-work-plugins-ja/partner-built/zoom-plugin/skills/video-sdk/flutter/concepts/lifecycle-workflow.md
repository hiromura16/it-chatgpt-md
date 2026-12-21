# ライフサイクルワークフロー

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/concepts/lifecycle-workflow.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/concepts/lifecycle-workflow.md`

# ライフサイクルワークフロー

Flutter Video SDK の統合に推奨される実行フロー:

1. SDK の初期化 `InitConfig` .
2. イベントリスナー(s)とアプリの状態ハンドラを登録します。
3. 署名されたトークンでセッションに参加してください。
4. スタート audio/video/share ヘルパーを介した流れ
5. 参加者・セッションイベントや品質テレメトリーの処理
6. セッションを離れ、清掃を実行します。

## シーケンス図

``````text
フラッタアプリ
  -> initSdk(initConfig) ディレクティブ
  -> Zoom動画SdkEventListenerを登録
  -> JoinSession(joinConfig) に参加
  -> 利用する audio/video/share/chat ヘルパー
  -> eventType コールバックの処理
  -> 休暇
  -> クリーンアップ
``````

---

<details>
<summary>原文を開く</summary>

````text
# Lifecycle Workflow

Recommended execution flow for Flutter Video SDK integrations:

1. Initialize SDK with `InitConfig`.
2. Register event listener(s) and app state handlers.
3. Join session with signed token.
4. Start audio/video/share flows through helpers.
5. Handle participant/session events and quality telemetry.
6. Leave session and run cleanup.

## Sequence Diagram

```text
Flutter App
  -> initSdk(initConfig)
  -> register ZoomVideoSdkEventListener
  -> joinSession(joinConfig)
  -> use audio/video/share/chat helpers
  -> handle EventType callbacks
  -> leaveSession
  -> cleanup
```
````

</details>
