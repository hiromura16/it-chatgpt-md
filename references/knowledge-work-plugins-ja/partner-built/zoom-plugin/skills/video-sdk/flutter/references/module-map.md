# モジュールマップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/flutter/references/module-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/flutter/references/module-map.md`

# モジュールマップ

## コアコア

- `native_zoom_videosdk` (セッション join/leave/init)
- `native_zoom_videosdk_event_listener` (イベントタイプ定数)

## メディア・セッションのヘルプ

- audio/video/share ヘルパー
- チャットヘルパーとコマンドチャネル
- ユーザー/セッションヘルパー
- 録画/ライブストリーム/ライブトランスクリプションヘルパー
- サブセッション、ホワイトボード、バーチャル背景、電話/CRCヘルパー

## モデル / enums

- ステータス列(録画、ライブストリーム、ネットワーク、デバイス)
- エラー列と失敗の理由
- セッション品質/統計オブジェクト

---

<details>
<summary>原文を開く</summary>

````text
# Module Map

## Core

- `native_zoom_videosdk` (session join/leave/init)
- `native_zoom_videosdk_event_listener` (EventType constants)

## Media and session helpers

- audio/video/share helpers
- chat helper and command channel
- user/session helpers
- recording/live stream/live transcription helpers
- subsession, whiteboard, virtual background, phone/CRC helpers

## Models / enums

- status enums (recording, live stream, network, device)
- error enums and failure reasons
- session quality/statistics objects
````

</details>
