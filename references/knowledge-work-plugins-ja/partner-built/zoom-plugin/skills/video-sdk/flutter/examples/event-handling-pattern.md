# イベントハンドリングパターン

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/examples/event-handling-pattern.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/examples/event-handling-pattern.md`

# イベントハンドリングパターン

SDKイベントリスナーを初期に結合し、リデュース/ステートマネージャーを1つずつルーティングする。

## パターン

1. 参加後、またはすぐにリスナーを登録します。
2. 地図 `EventType` ハンドラの値。
3. ハンドラの副作用を最小限に抑え、予測可能にしてください。

## 優先順位付けする典型的なイベント

- セッション参加/リーブ
- user join/leave/video/audio ステータス
- シェアステータス
- エラーと購読失敗イベント
- チャット/コマンド チャネル イベント

## 最小リアルタイムメディアUXチェックリスト

実用的な2デバイス検証には、これらの制御とビューが含まれます。

- 参加・退会
- ローカルマイクミュート
- ローカルビデオオンオフ
- カメラスイッチ
- スピーカートグル
- 遠隔参加者のビデオタイル
- イベントログパネル(タイムスタンプ)

## リモートメディアレンダリングパターン

- セッションに参加して、現在のユーザーを獲得し、ローカルプレビュー+リモートタイルをレンダリングします。
- `onUserJoin` と `onUserLeave` で、参加者リストを更新し、リレンダーします。
- `onUserVideoStatusChanged` と `onUserAudioStatusChanged` では、イベントから UI の状態を更新します(楽観的な状態がない場合)。
- 参加者リストのリフレッシュのために、コードパスを1つ保存して、状態のドリフトを避けましょう。

---

<details>
<summary>原文を開く</summary>

````text
# Event Handling Pattern

Bind the SDK event listener early and route events through one reducer/state manager.

## Pattern

1. Register listener before or immediately after join.
2. Map `EventType` values to handlers.
3. Keep handler side-effects minimal and predictable.

## Typical events to prioritize

- session join/leave
- user join/leave/video/audio status
- share status
- error and subscribe-fail events
- chat/command channel events

## Minimum realtime media UX checklist

For practical 2-device validation, include these controls and views:

- join / leave session
- local mic mute-unmute
- local video on-off
- camera switch
- speaker toggle
- remote participant video tiles
- event log panel (timestamped)

## Remote media rendering pattern

- On session join, fetch current users and render local preview + remote tiles.
- On `onUserJoin` and `onUserLeave`, refresh participant list and rerender.
- On `onUserVideoStatusChanged` and `onUserAudioStatusChanged`, update UI state from events (avoid optimistic-only state).
- Keep one code path for participant list refresh to avoid state drift.
````

</details>
