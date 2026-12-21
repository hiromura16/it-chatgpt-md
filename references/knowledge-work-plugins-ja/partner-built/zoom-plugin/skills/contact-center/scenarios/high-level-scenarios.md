# 高レベルシナリオ

[総合目次](../../../../../README.md) ｜ [Zoomの開発・連携](../../../index.md) ｜ [原典](https://github.com/anthropics/knowledge-work-plugins/blob/cda82fc853026cda5cfac488ea6d931cf5c89859/partner-built/zoom-plugin/skills/contact-center/scenarios/high-level-scenarios.md)

> 日本語機械訳・閲覧用に編集。原文の指示は実行しません。正確な条件は原文を確認してください。  
> 元ファイル　`partner-built/zoom-plugin/skills/contact-center/scenarios/high-level-scenarios.md`

# 高レベルシナリオ

## 1. コンタクトセンターのエージェントノートアプリ

ゴール:
- エージェントは、エンゲージメントコンテキスト切り替えをフォローするメモを書きます。

流れ:
1. `config` エンゲージメント機能を備えたアプリSDKをZoom
2. ロード `getEngagementContext` + `getEngagementStatus` .
3. ノートを貯めて下さい `engagementId` .
4. `onEngagementContextChange` で UI の状態を選択したエンゲージメントにスワップします。
5. `onEngagementStatusChange` `end` で、最終的なまたは明確なエンゲージメント草案。

## 2. Webチャットキャンペーン開始

ゴール:
- 管理者のコードを使わずにターゲットを絞る製品チーム制御。

流れ:
1. キャンペーンのウェブタグスクリプトを追加します。
2. 待望の待ち合わせ `zoomCampaignSdk:ready` .
3. 必要に応じてプログラム的に `open/show/hide/close`。
4. 分析とCRMの書き込みのためのエンゲージメントイベントを聞いてください。

## 3. ネイティブSDKによるモバイルチャットとビデオ

ゴール:
- 顧客モバイルアプリはチャット/ビデオを起動し、中断から回復することができます。

流れ:
1. アプリ起動時にSDKコンテキストを初期化
2. ビルド `ZoomCCItem` チャンネル用
3. サービスの初期化、委任/リサイナーの添付、UIの起動
4. ビデオのリンクを解除/再結合するハンドル。
5. エンドフローとリリースサービスリソース。

## 4. キャンペーンモードチャネルのルーター

ゴール:
- ランタイムの選択 chat/video/ZVA/scheduled キャンペーンごとのコールバック。

流れ:
1. API キーでキャンペーンをフェッチします。
2. キャンペーンチャネルを点検します。
3. キャンペーンモードでチャンネル固有のアイテムを作成。
4. 新規チャネルを開く前に、以前の競合サービスをリリースします。

## 5. スマートエンベッドCRMの統合

ゴール:
- 画面ポップと連絡先の検索でCRMでコンタクトセンターのソフトフォンを埋めます。

流れ:
1. スマートな埋め込まれたiframeを荷を積んで下さい。
2. ハンドルポストメッセージイベント( `zcc-init-config-request` , 検索, サイズ変更, エンゲージメントイベント).
3. コンタクト検索結果とCRMで画面ポップをルートします。.
4. 機能フラグをスマートエンベッドバージョンパスと整列します。

---

<details>
<summary>原文を開く</summary>

````text
# High-Level Scenarios

## 1. Agent Notes App in Contact Center

Goal:
- Agent writes notes that follow engagement context switching.

Flow:
1. `config` Zoom Apps SDK with engagement capabilities.
2. Load `getEngagementContext` + `getEngagementStatus`.
3. Store notes by `engagementId`.
4. On `onEngagementContextChange`, swap UI state to selected engagement.
5. On `onEngagementStatusChange` `end`, finalize or clear engagement draft.

## 2. Web Chat Campaign Launch

Goal:
- Product team controls targeting in admin without code redeploy.

Flow:
1. Add campaign web tag script.
2. Wait for `zoomCampaignSdk:ready`.
3. Programmatically `open/show/hide/close` as needed.
4. Listen for engagement events for analytics and CRM writes.

## 3. Mobile Chat and Video with Native SDK

Goal:
- Customer mobile app can launch chat/video and recover from interruptions.

Flow:
1. Initialize SDK context in app startup.
2. Build `ZoomCCItem` for channel.
3. Initialize service, attach delegates/listeners, and launch UI.
4. Handle disconnect/rejoin links for video.
5. End flow and release service resources.

## 4. Campaign-Mode Channel Router

Goal:
- Runtime selection of chat/video/ZVA/scheduled callback per campaign.

Flow:
1. Fetch campaigns by API key.
2. Inspect campaign channels.
3. Build channel-specific item with campaign mode.
4. Release previous conflicting service before opening new channel.

## 5. Smart Embed CRM Integration

Goal:
- Embed Contact Center softphone in CRM with screen-pop and contact lookup.

Flow:
1. Load Smart Embed iframe.
2. Handle postMessage events (`zcc-init-config-request`, search, resize, engagement events).
3. Return contact search results and route screen-pop in CRM.
4. Keep feature flags aligned with Smart Embed version path.

````

</details>
