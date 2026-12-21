# 建築・ライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/virtual-agent/concepts/architecture-and-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/virtual-agent/concepts/architecture-and-lifecycle.md`

# 建築・ライフサイクル

## 建築設計

``````text
Webまたはモバイルホストアプリ
  → ZoomキャンペーンSDK(zcc-sdk.js)
  -> キャンペーンやエントリールーティング
  -> ボット会話状態
  -> ネイティブブリッジ(Android/iOS)
  -> オプションバックエンドの自動化(OAuth + REST KB API)
``````

## ライフサイクル

1. ボットフローとキャンペーン/エントリー構成のプロビジョニング
2. SDK のスニペットを埋め、ランタイムの設定 ( `apikey` , `env` , ユーザコンテキスト) を提供します。
3. 準備を待ってから、イベントコールバックを登録します。
4. エンゲージメントを開始または表示する ( `open` , `show` ).
5. イベントに反応する( `open` , `close` , `engagement_started` , `engagement_ended` ).
6. モバイルラッパーの場合、橋渡しイベント(`support_handoff`、出口、URLコマンド)を転送します。
7. エンドセッション( `endChat`)と離脱処理器。

## バージョンドリフトノート

- ドキュメントでは、"仮想エージェント" のネーミングを使用します。
- 正式なサンプルリポジトリには、検索とコードマッピングを誤解させることができる古いネーミング(`virtual-assistant`、`liveSDK`)が含まれています。

---

<details>
<summary>原文を開く</summary>

````text
# Architecture and Lifecycle

## Architecture

```text
Web or Mobile Host App
  -> Zoom Campaign SDK (zcc-sdk.js)
  -> Campaign or Entry routing
  -> Bot conversation state
  -> Optional native bridge (Android/iOS)
  -> Optional backend automation (OAuth + REST KB APIs)
```

## Lifecycle

1. Provision bot flow and campaign/entry configuration.
2. Embed SDK snippet and provide runtime config (`apikey`, `env`, user context).
3. Wait for readiness, then register event callbacks.
4. Start or show engagement (`open`, `show`).
5. React to events (`open`, `close`, `engagement_started`, `engagement_ended`).
6. For mobile wrappers, forward bridge events (`support_handoff`, exit, URL commands).
7. End session (`endChat`) and detach handlers.

## Version Drift Notes

- Documentation now uses "Virtual Agent" naming.
- Official sample repositories still contain older naming (`virtual-assistant`, `liveSDK`) that can mislead search and code mapping.
````

</details>
