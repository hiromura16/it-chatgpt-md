# イベントハンドリングパターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/examples/event-handling-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/examples/event-handling-pattern.md`

# イベントハンドリングパターン

初期にリスナーをアタッチし、集中型のステートハンドラでイベントのすべてのタイプをルーティングします。

## 優先イベント

- セッション参加/リーブとエラーイベント
- user/video/audio/share ステータス変更
- チャット+コマンドチャネルイベント
- 記録・転写状況イベント

## パターン

1. リスナーをアプリ/セッションルートの近くで登録します。
2. 地図イベントのペイロードをタイプされた状態の更新にマップします。
3. クリーンアップを保ち、アンマウント/リーブでリスナーを削除してください。

## 実用的なカスタムUIベースライン

製造のようなテスト サーフェスのために、単一のカスタム セッション スクリーンをとりあえず実行して下さい:

- 参加/アクションを離れる
- ローカルコントロール:ミュート・アンミュート、ビデオオンオフ
- 装置制御:カメラ スイッチ、スピーカーのトグル
- 遠隔参加者のビデオ タイル
- タイムスタンプイベントログパネル

コアメディアやイベントパスの高速検証を、サンプルナビゲーションの複雑さに依存することなく実現します。

---

<details>
<summary>原文を開く</summary>

````text
# Event Handling Pattern

Attach listener(s) early and route all event types through a centralized state handler.

## Prioritized events

- session join/leave and error events
- user/video/audio/share status changes
- chat + command channel events
- recording/transcription status events

## Pattern

1. Register listeners once near app/session root.
2. Map event payloads to typed state updates.
3. Keep cleanup to remove listeners on unmount/leave.

## Practical custom UI baseline

For a production-like test surface, implement a single custom session screen with:

- Join / leave actions
- Local controls: mute-unmute, video on-off
- Device controls: camera switch, speaker toggle
- Remote participant video tiles
- Timestamped event log panel

This minimal UI gives fast validation of core media and event paths without relying on sample navigation complexity.
````

</details>
