# ビデオSDKセッションのライフサイクル(ジョイント、ストリーム、レンダリング、退去)

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/references/session-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/references/session-lifecycle.md`

## 定義情報

タイトル:「ビデオSDKセッションのライフサイクル(ジョイント、ストリーム、レンダリング、退去)」


# ビデオSDKセッションのライフサイクル(ジョイント、ストリーム、レンダリング、退去)

注文からAPIを呼び出すことで、多くの「ビデオが表示されない」と「オーディオが起動しない」スレッドが発生します。

## キヤノンオーダー

1. クライアントを作成する
2. `init`
3. `join`
4. 参加後、ストリーム( `getMediaStream`)を取得
5. イベントに基づく音声/ビデオおよびレンダリングの開始
6. セッションを離れ、清掃

## 共通ゴッチャ: `getMediaStream()` タイミング

Web では、`client.getMediaStream()` は、`join` 以降にのみ有効です。

## レンダリングはでき事運転されたです

必ず確認して下さい:

- 参加・イベントを聴く
- ピアビデオの状態の変更を監視
- ピアが開始/停止ビデオのときのビデオ要素を添付/取り外して下さい

## UI Toolkitのメモ

UI Toolkit を使う場合:

- ツールキットはほとんどのライフサイクル/レンダリングを管理できます
- 「カスタム」(例、スナップショット、画面共有検出)が必要な場合は、ツールキットが、そのことを明示するか、またはSDK APIを過度に使用しなければならないかどうかを確認します。

---

<details>
<summary>原文を開く</summary>

````text
---
title: "Video SDK Session Lifecycle (Join, Stream, Render, Leave)"
---

# Video SDK Session Lifecycle (Join, Stream, Render, Leave)

Many “video not showing” and “audio not starting” threads are caused by calling APIs out of order.

## Canonical Order

1. Create client
2. `init`
3. `join`
4. Get stream (`getMediaStream`) after join
5. Start audio/video and render based on events
6. Leave session and cleanup

## Common Gotcha: `getMediaStream()` Timing

On Web, `client.getMediaStream()` is only valid after `join`.

## Rendering Is Event-Driven

Make sure you:

- listen for join/leave events
- listen for peer video state changes
- attach/detach video elements when peers start/stop video

## UI Toolkit Notes

If using UI Toolkit:

- let Toolkit manage most lifecycle/rendering
- when you need something “custom” (e.g., snapshot, screen-share detection), confirm whether Toolkit exposes that or whether you must use underlying SDK APIs

````

</details>
