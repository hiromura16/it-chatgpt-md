# コンタクトセンターの統合

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/general/use-cases/contact-center-integration.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/general/use-cases/contact-center-integration.md`

# コンタクトセンターの統合

アプリ、ウェブ、モバイル面を横断するZoom Contact Center でサポートとエンゲージメントワークフローを構築します。

## 必要なスキル

- `contact-center` (予備)
- `zoom-apps-sdk`(Zoomクライアントのコンタクトセンターアプリの場合)
- `zoom-rest-api` (コンタクトセンターAPIの自動化用)
- `zoom-oauth`(承認パターン)

## 表面を選ぶ

1. Zoomクライアントのコンタクトセンターアプリ:
- エンゲージメント API/events と state を組み合わせて使う `engagementId` .
2. ウェブサイトを埋め込む:
- キャンペーン/web SDK スクリプトを、読みやすさで利用します。
3. ネイティブモバイル:
- Android/iOS SDK のライフサイクルパターンを使用する。

## コアアーキテクチャ

1. コンテキストとアイデンティティを初期化します。
2. チャンネルサービスを開始 ( chat/video/ZVA/scheduled コールバック).
3. エンゲージメントイベントやコンテクストスイッチの処理
4. パーシストエンゲージメントスコープ付きワークフロー状態。
5. エンドおよびクリーンアップチャネルサービス。

## 高付加価値ユースケース

- エンゲージメントがキーにしているエージェントノートアプリ。
- スマートエンベッドイベントとのCRM統合。
- チャット/ビデオチャネルへのキャンペーン主導ルーティング。
- ネイティブアプリは、ビデオセッションをドロップするフローを再結合します。

## どこへ行こうか

- `../../contact-center/SKILL.md`
- `../../contact-center/RUNBOOK.md`

---

<details>
<summary>原文を開く</summary>

````text
# Contact Center Integration

Build support and engagement workflows with Zoom Contact Center across app, web, and mobile surfaces.

## Skills Needed

- `contact-center` (primary)
- `zoom-apps-sdk` (for Contact Center apps in Zoom client)
- `zoom-rest-api` (for Contact Center API automation)
- `zoom-oauth` (for authorization patterns)

## Choose the Surface

1. Contact Center app in Zoom client:
- Use engagement APIs/events and state by `engagementId`.
2. Website embed:
- Use campaign/web SDK scripts with readiness gating.
3. Native mobile:
- Use Android/iOS SDK service lifecycle patterns.

## Core Architecture

1. Initialize context and identity.
2. Start channel service (chat/video/ZVA/scheduled callback).
3. Handle engagement events and context switches.
4. Persist engagement-scoped workflow state.
5. End and cleanup channel services.

## High-Value Use Cases

- Agent notes app keyed by engagement.
- CRM integration with Smart Embed events.
- Campaign-driven routing to chat/video channels.
- Native app rejoin flow for dropped video sessions.

## Where to Go Next

- `../../contact-center/SKILL.md`
- `../../contact-center/RUNBOOK.md`
````

</details>
