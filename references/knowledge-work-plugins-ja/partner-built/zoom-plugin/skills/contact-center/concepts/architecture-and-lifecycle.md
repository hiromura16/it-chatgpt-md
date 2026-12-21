# コンタクトセンターの建築とライフサイクル

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/concepts/architecture-and-lifecycle.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/concepts/architecture-and-lifecycle.md`

# コンタクトセンターの建築とライフサイクル

このドキュメントは、コンタクトセンターアプリ、ウェブ、モバイル統合を横断する安定したアーキテクチャパターンを定義します。

## 建築層

1. 統合の表面
- Zoomコンタクトセンターアプリ(Zoomクライアント埋め込みWebview)
- 外部サイト上でのWeb SDK/Campaign SDK
- Android/iOS ネイティブ SDK

2. エンゲージメント状態レイヤー
- 現在の `engagementId` .
- エンゲージメント状況( `start` , `hold` , `resume` , `end` )。
- エンゲージメントスコープドのデータを生成します。

3. チャネル サービス層
- チャット
- 映像。
- ZVA.
- スケジュールされたコールバック。

4. 持続的な層
- 一時的なパーエンゲージメント状態キャッシュ(ローカルストレージやバックエンドセッションストアのフロントエンド)。
- 長期にわたるワークフローとコンプライアンス・ロギングのためのオプションのバックエンドの永続性。

## キヤノンのライフサイクル

1. コンテキストを初期化します。
2. 積極的なエンゲージメントコンテキストを決定します。
3. チャネルサービス/クライアントの構築/初期化
4. UIを起動する前にコールバックを登録します。
5. チャンネルビューを開始します。
6. プロセスステータス/コンテキストイベント。
7. エンドおよびクリーンアップ。

## コンテキストスイッチング契約

- 第一次状態のキーとして `engagementId` を扱います。
- メッセージングチャネルのメモリに単一のエンゲージメントを想定してはならない。
- 各エンゲージメントコンテキストの変更で状態を復元します。
- エンドステートロジックが完了したときにのみ、エンゲージメント状態をクリアまたはアーカイブします。

## イベント駆動契約

- 第一次戦略として投票しないでください。
- 早期に購読し、ハンドラを落とす。
- 注文や繰り返しイベントを安全に処理します。

## キャンペーンモードパターン

1. キャンペーン API キーでキャンペーンをフェッチします。
2. `translatedCampaignChannels` からチャネルを選択します。
3. チャンネル項目を`useCampaignMode=true`で作成します。
4. サービスUIを起動します。
5. チャネルを切り替える際の競合チャネルサービスをリリース。

## セキュリティとアイデンティティ

- コンタクトセンターアプリのシナリオで明示的なユーザー/セッション ID リフレッシュパス ( `authorize` , `getAppContext` ) を使用します。
- PWA の流れは、`x-zoom-app-context` ヘッダーに依存しません。
- OAuth とアプリのコンテキストをバックエンドに復号化できる状態に保ちます。

---

<details>
<summary>原文を開く</summary>

````text
# Contact Center Architecture and Lifecycle

This document defines a stable architecture pattern that works across Contact Center app, web, and mobile integrations.

## Architecture Layers

1. Integration Surface
- Zoom Contact Center App (Zoom client embedded webview).
- Web SDK/Campaign SDK on external sites.
- Android/iOS native SDK.

2. Engagement State Layer
- Current `engagementId`.
- Engagement status (`start`, `hold`, `resume`, `end`).
- Engagement-scoped draft data.

3. Channel Service Layer
- Chat.
- Video.
- ZVA.
- Scheduled Callback.

4. Persistence Layer
- Transient per-engagement state cache (frontend local storage or backend session store).
- Optional backend persistence for long-running workflows and compliance logging.

## Canonical Lifecycle

1. Initialize context.
2. Determine active engagement context.
3. Build/init channel service/client.
4. Register callbacks before launching UI.
5. Start channel view.
6. Process status/context events.
7. End and cleanup.

## Context-Switching Contract

- Treat `engagementId` as the primary state key.
- Never assume a single engagement in memory for messaging channels.
- Restore state on each engagement context change.
- Clear or archive engagement state only when end-state logic is complete.

## Event-Driven Contract

- Do not poll as a primary strategy.
- Subscribe early and keep handlers idempotent.
- Handle out-of-order or repeated events safely.

## Campaign Mode Pattern

1. Fetch campaigns with campaign API key.
2. Pick channel from `translatedCampaignChannels`.
3. Create channel item with `useCampaignMode=true`.
4. Launch service UI.
5. Release conflicting channel services when switching channels.

## Security and Identity

- Use explicit user/session identity refresh paths (`authorize`, `getAppContext`) for Contact Center app scenarios.
- For PWA flows, do not depend on `x-zoom-app-context` header.
- Keep OAuth and app context decryption on backend where possible.

````

</details>
