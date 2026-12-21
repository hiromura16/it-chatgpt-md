# モジュールマップ

[総合目次](../../../../../../README.md) ｜ [Zoomの開発・連携](../../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/video-sdk/react-native/references/module-map.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/video-sdk/react-native/references/module-map.md`

# モジュールマップ

## コアラッパー

- `native/ZoomVideoSdk`
- プロバイダー/ホットモジュール (1 `ZoomVideoSdkProvider`、 `hooks/useZoom` 、 `hooks/useSdkHandler` 、 `hooks/useSdkEventListener` )

## ヘルパー

- セッション/ユーザーヘルパー
- audio/video/share ヘルパー
- チャット + コマンドチャネル
- 録画/ライブストリーム/ライブトランスクリプション
- phone/CRC/annotation/subsession ヘルパー

## 種類と列

- 参加/init 設定タイプ
- イベント列/型図
- error/status/permission/resolution 列

---

<details>
<summary>原文を開く</summary>

````text
# Module Map

## Core wrapper

- `native/ZoomVideoSdk`
- provider/hooks modules (`ZoomVideoSdkProvider`, `hooks/useZoom`, `hooks/useSdkHandler`, `hooks/useSdkEventListener`)

## Helpers

- session/user helpers
- audio/video/share helpers
- chat + command channel
- recording/live stream/live transcription
- phone/CRC/annotation/subsession helpers

## Types and enums

- join/init config types
- event enum/type map
- error/status/permission/resolution enums
````

</details>
